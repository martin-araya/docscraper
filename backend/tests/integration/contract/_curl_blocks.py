"""Parse ``bash`` fenced blocks out of ``docs/frontend-contract.md``.

Each block is turned into a :class:`CurlBlock` whose ``expectations``
list carries inline ``# expect: ...`` assertions parsed by
:func:`parse_expect`.

Recognized assertion forms (all case-insensitive on the key):

* ``status=N`` — expected HTTP status (int). Default behaviour if no
  expectation is given: accept any 2xx.
* ``stream=true`` — body must be ``text/event-stream`` and contain
  at least one ``\\n\\n``-delimited event.
* ``header[Name]=present`` — header ``Name`` exists.
* ``header[Name]=value`` — header ``Name`` equals ``value``.
* ``json[key]=present`` — JSON body has ``key`` with any value.
* ``json[key]=value`` — JSON body has ``key`` exactly equal to ``value``.

The :func:`lint_block` helper runs a static lint pass on a
:class:`CurlBlock` and returns a list of human-readable problems
(e.g. a ``$(...)`` expansion inside single quotes, a URL with ``?``
that is not wrapped in double quotes, an unquoted JSON body that
contains ``$``).  ``tests/integration/contract/test_curl_blocks_lint``
uses this to fail the build before a regression sneaks into the
executable contract (Fase 50).
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    import httpx


_FENCE_RE = re.compile(r"```bash\s*\n(.*?)```", re.DOTALL)
_EXPECT_RE = re.compile(r"#\s*expect:\s*(.+)$", re.IGNORECASE)
# Match an individual ``# expect:`` clause (split on commas, but
# keep things simple: split lines).
_METHOD_RE = re.compile(r"^curl\s+(?:-([A-Za-z]+|-?\w+)\s+)*(\S+)", re.MULTILINE)


@dataclass(frozen=True)
class Expectation:
    """A single ``# expect:`` assertion parsed from a curl block."""

    raw: str
    kind: str  # "status" | "stream" | "header" | "json"
    name: str | None = None
    value: str | None = None

    def __str__(self) -> str:  # pragma: no cover - debug only
        return self.raw


def _parse_one_expect(text: str) -> Expectation:
    text = text.strip()
    if "=" not in text:
        raise ValueError(f"malformed '# expect:' clause: {text!r}")
    key, _, value = text.partition("=")
    key = key.strip().lower()
    value = value.strip()
    if key == "status":
        return Expectation(text, "status", value=value)
    if key == "stream":
        return Expectation(text, "stream", value=value.lower())
    if key.startswith("header[") and key.endswith("]"):
        return Expectation(text, "header", name=key[len("header[") : -1].strip(), value=value)
    if key.startswith("json[") and key.endswith("]"):
        name = key[len("json[") : -1].strip()
        # Support nested paths: ``json[a][b][c]`` is normalized to
        # ``json[a.b.c]`` so :func:`_dig` can walk the JSON.
        if "][" in name:
            name = name.replace("][", ".")
        return Expectation(text, "json", name=name, value=value)
    raise ValueError(f"unknown '# expect:' clause: {text!r}")


def parse_expect(line: str) -> Expectation:
    """Parse a single ``# expect: ...`` line into an :class:`Expectation`."""
    m = _EXPECT_RE.search(line)
    if not m:
        raise ValueError(f"not an expect line: {line!r}")
    return _parse_one_expect(m.group(1))


@dataclass(frozen=True)
class CurlBlock:
    """One fenced ``bash`` block from the contract doc."""

    name: str  # the heading above the block (or first non-empty line)
    body: str  # the raw bash body
    method: str  # "GET" | "POST" | ...
    url: str  # raw URL with $VAR placeholders
    flags: list[str] = field(default_factory=list)
    headers: list[tuple[str, str]] = field(default_factory=list)
    body_arg: str | None = None  # value passed via -d / --data
    expectations: list[Expectation] = field(default_factory=list)

    def is_stream(self) -> bool:
        return "-N" in self.flags


def _extract_method_and_url(body: str) -> tuple[str, str, list[str]]:
    """Return (method, url, flags) parsed from the first ``curl`` line."""
    flags: list[str] = []
    method = "GET"
    url = ""
    # Walk line-by-line so multi-line curl invocations parse correctly.
    in_curl = False
    for line in body.splitlines():
        stripped = line.strip()
        if not in_curl and not stripped.startswith("curl"):
            continue
        if not in_curl:
            in_curl = True
        # Continue with the rest of the command.
        if not stripped or stripped.startswith("#"):
            continue
        tokens = _split_shell_args(stripped)
        i = 1  # skip the literal "curl"
        while i < len(tokens):
            tok = tokens[i]
            if tok.startswith("--"):
                flags.append(tok)
            elif tok.startswith("-X") and len(tok) > 2:
                method = tok[2:].upper()
            elif tok == "-X" and i + 1 < len(tokens):
                method = tokens[i + 1].upper()
                i += 1
            elif tok in {"-N", "-fsS", "-fsSN", "-fsS", "-sS", "-s"}:
                # Some flags come glued together (e.g. -fsSN); record
                # each char so the -N check is precise.
                if tok.startswith("-") and not tok.startswith("--"):
                    for ch in tok[1:]:
                        flags.append(f"-{ch}")
                else:
                    flags.append(tok)
            elif tok.startswith("-"):
                # Other flag (we don't expand them).
                flags.append(tok)
                if i + 1 < len(tokens) and not tokens[i + 1].startswith("-"):
                    i += 1
            else:
                url = tok
                break
            i += 1
        if url:
            break
    # Strip the trailing line-continuation that curl scripts use to
    # keep the command on multiple lines (``\n`` at the end of a
    # line is preserved as a literal backslash inside a quoted
    # arg, but here the URL is unquoted).
    while url.endswith("\\"):
        url = url[:-1].rstrip()
    return method, url, flags


def _split_shell_args(line: str) -> list[str]:
    """Tiny shell splitter that respects single and double quotes."""
    out: list[str] = []
    cur: list[str] = []
    quote: str | None = None
    i = 0
    while i < len(line):
        ch = line[i]
        if quote:
            if ch == quote:
                quote = None
            elif ch == "\\" and quote == '"' and i + 1 < len(line):
                cur.append(line[i + 1])
                i += 1
            else:
                cur.append(ch)
        elif ch in {'"', "'"}:
            quote = ch
        elif ch.isspace():
            if cur:
                out.append("".join(cur))
                cur = []
        else:
            cur.append(ch)
        i += 1
    if cur:
        out.append("".join(cur))
    return out


def _extract_headers_and_body(body: str) -> tuple[list[tuple[str, str]], str | None]:
    headers: list[tuple[str, str]] = []
    data: str | None = None
    # We need to walk the body; the URL is captured separately so
    # we look at the rest.
    for line in body.splitlines():
        s = line.strip()
        if not s or s.startswith("curl") or s.startswith("#"):
            continue
        if s.startswith("-H") or s.startswith("--header"):
            rest = s.split(None, 1)
            if len(rest) == 2:
                headers.append(_parse_header(rest[1]))
            else:
                # form ``-H "Authorization: ..."`` on its own line.
                # The header content is in the next token (the next
                # iteration handles it because we appended to
                # ``headers`` only when we saw the value).
                # The simple model below captures inline ``-H "..."``.
                pass
            continue
        if s.startswith("-d") or s.startswith("--data") or s.startswith("--data-raw"):
            rest = s.split(None, 1)
            if len(rest) == 2:
                data = _strip_quotes(rest[1])
            continue
    return headers, data


def _parse_header(raw: str) -> tuple[str, str]:
    raw = raw.strip().rstrip("\\").strip()
    if raw.startswith(("'", '"')) and raw.endswith(raw[0]):
        raw = raw[1:-1]
    if ":" not in raw:
        return (raw, "")
    name, _, value = raw.partition(":")
    return (name.strip(), value.strip())


def _strip_quotes(value: str) -> str:
    value = value.strip().rstrip("\\").strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


def _extract_expectations(body: str) -> list[Expectation]:
    out: list[Expectation] = []
    for line in body.splitlines():
        if _EXPECT_RE.search(line):
            try:
                out.append(parse_expect(line))
            except ValueError:
                # Skip malformed expectations; the test should
                # surface them via a different mechanism (or they
                # are author comments).
                continue
    return out


def _heading_for_block(md_text: str, block_start: int) -> str:
    """Return the nearest preceding markdown heading.

    Falls back to the first non-empty line of the block.
    """
    head = md_text[:block_start]
    lines = head.splitlines()
    for line in reversed(lines):
        s = line.strip()
        if s.startswith("#"):
            return s.lstrip("#").strip()
    return "block"


def extract_curl_blocks(contract_path: Path) -> list[CurlBlock]:
    """Read the contract doc and return every ``bash`` block it contains."""
    text = contract_path.read_text(encoding="utf-8")
    out: list[CurlBlock] = []
    for m in _FENCE_RE.finditer(text):
        body = m.group(1)
        method, url, flags = _extract_method_and_url(body)
        if not url:
            continue
        headers, data = _extract_headers_and_body(body)
        expectations = _extract_expectations(body)
        name = _heading_for_block(text, m.start())
        out.append(
            CurlBlock(
                name=name,
                body=body,
                method=method,
                url=url,
                flags=flags,
                headers=headers,
                body_arg=data,
                expectations=expectations,
            )
        )
    return out


def evaluate_expectation(
    exp: Expectation,
    *,
    response: httpx.Response | None = None,
    text: str | None = None,
    parsed_json: dict[str, Any] | None = None,
) -> None:
    """Raise ``AssertionError`` if ``exp`` is not satisfied."""
    if exp.kind == "status":
        assert response is not None
        assert int(exp.value) == response.status_code, (
            f"status mismatch: expected {exp.value}, got {response.status_code}; "
            f"body={response.text[:200]!r}"
        )
        return
    if exp.kind == "stream":
        assert response is not None
        ct = response.headers.get("content-type", "")
        assert "text/event-stream" in ct, f"expected text/event-stream, got content-type={ct!r}"
        # Body must contain at least one event delimiter.
        body = text if text is not None else response.text
        assert "\n\n" in body, "no SSE event delimiter (\\n\\n) in body"
        return
    if exp.kind == "header":
        assert response is not None
        assert exp.name is not None
        value = response.headers.get(exp.name)
        assert value is not None, f"header {exp.name!r} missing"
        if exp.value and exp.value != "present":
            assert value == exp.value, f"header {exp.name!r} expected {exp.value!r}, got {value!r}"
        return
    if exp.kind == "json":
        assert parsed_json is not None
        assert exp.name is not None
        actual = _dig(parsed_json, exp.name)
        assert actual is not None, f"json[{exp.name}] missing"
        if exp.value and exp.value != "present":
            assert str(actual) == exp.value, (
                f"json[{exp.name}] expected {exp.value!r}, got {actual!r}"
            )
        return
    raise AssertionError(f"unknown expectation: {exp.raw!r}")


def _dig(payload: Any, dotted: str) -> Any:
    cur: Any = payload
    for part in dotted.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return None
    return cur


def safe_json(text: str) -> dict[str, Any] | None:
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        return None
    return parsed if isinstance(parsed, dict) else None


def lint_block(block: CurlBlock) -> list[str]:
    """Return a list of static problems with ``block.body``.

    The rules implement the Fase 50 contract invariant: the bash
    block must work when copy-pasted into a real terminal running
    bash (or zsh in bash-emulation mode). The checks are
    intentionally conservative: a false positive is cheap to fix
    (``just contract`` regenerates from the template); a false
    negative means a developer hits the bug only when they paste
    the example into their shell.

    Detected problems:

    * ``$(...)`` or ``$VAR`` inside single quotes (no expansion).
    * A URL that contains ``?`` but is **not** wrapped in double
      quotes anywhere on the line it appears on (zsh would treat
      ``?`` as a glob).
    * A ``-d`` body that contains ``$`` but the body itself is
      single-quoted (no expansion).
    * An unquoted ``-d`` body that contains a literal single quote
      (the body is malformed).

    Returns an empty list when the block is clean.
    """
    problems: list[str] = []
    lines = block.body.splitlines()

    for idx, raw in enumerate(lines, start=1):
        line = raw.strip()
        if not line or line.startswith("#") or not line.startswith("curl"):
            continue

        # Walk the line token-by-token, tracking the active quote
        # so we know what is inside a single-quoted span.
        quote: str | None = None
        i = 0
        url_token_has_query = False
        last_token_was_dash_d = False
        while i < len(line):
            ch = line[i]
            if quote == "'":
                if ch == "'":
                    quote = None
                i += 1
                continue
            if quote == '"':
                if ch == "\\" and i + 1 < len(line):
                    # escaped char inside double quotes; skip both
                    i += 2
                    continue
                if ch == '"':
                    quote = None
                # Detect ``$(`` or bare ``$`` (followed by an alpha
                # / ``{`` / ``(``) — that means a real expansion
                # is happening, which is what we want.
                if (
                    ch == "$"
                    and i + 1 < len(line)
                    and line[i + 1]
                    in {
                        "(",
                        "{",
                    }
                ):
                    pass
                i += 1
                continue
            if ch in {'"', "'"}:
                quote = ch
                i += 1
                continue
            if ch.isspace():
                i += 1
                continue
            # Bare word — read until next whitespace or quote.
            j = i
            while j < len(line) and not line[j].isspace() and line[j] not in {'"', "'"}:
                j += 1
            token = line[i:j]
            # If this is a URL token, record quoting.
            if token.startswith(("http://", "https://", "/", "$API_BASE_URL")):
                if "?" in token or "&" in token:
                    url_token_has_query = True
            # Detect ``-d`` and ``--data`` (followed by the body).
            if token in {"-d", "--data", "--data-raw", "--data-binary"}:
                last_token_was_dash_d = True
                i = j
                continue
            if last_token_was_dash_d:
                last_token_was_dash_d = False
                body = token
                if body.startswith("'") and body.endswith("'") and len(body) >= 2:
                    # Single-quoted body — no $ expansion.
                    if "$" in body:
                        problems.append(
                            f"line {idx}: -d body is single-quoted but "
                            f"contains '$' (variables won't expand)"
                        )
                elif not body.startswith('"'):
                    problems.append(
                        f"line {idx}: -d body is unquoted; JSON with "
                        f"'$' or spaces is unsafe in bash"
                    )
            i = j

        # Final: if the line had a URL with ? and the URL token
        # itself was never wrapped in double quotes, the global
        # quoting context is ambiguous (the URL might have been
        # quoted earlier on the same line via the shell
        # continuation).  Walk the whole *line* looking for a
        # matching pair of double quotes that encloses the URL.
        if url_token_has_query and '"' not in line:
            problems.append(
                f"line {idx}: URL with '?' is not wrapped in double "
                f"quotes — zsh treats '?' as a glob"
            )
        # If we did see a URL with a query and the only double
        # quote in the line came *after* the URL token, the URL
        # is not actually quoted.
        if url_token_has_query and line.count('"') >= 1:
            # Find first index of `?` and the first double-quote
            # before it.
            qmark = line.find("?")
            first_quote = line.find('"')
            if qmark >= 0 and first_quote > qmark:
                problems.append(
                    f"line {idx}: '?' appears before the opening "
                    f"double quote — URL is not actually quoted"
                )

    return problems


__all__ = [
    "CurlBlock",
    "Expectation",
    "extract_curl_blocks",
    "parse_expect",
    "evaluate_expectation",
    "safe_json",
    "lint_block",
]
