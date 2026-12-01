"""Known programming language identifiers (Phase 10).

The list is intentionally small and focused on the languages the
target doc sites use (Rust, JavaScript/TypeScript, Python, shell,
SQL, common config formats, etc.). It is the source of truth for
:class:`docscraper.convert.code.detect_language` — when a candidate
language is not in this set the code block is reported as unfenced
and the bench stage computes the ratio of unfenced blocks.
"""

from __future__ import annotations

KNOWN_LANGUAGES: frozenset[str] = frozenset(
    {
        "",
        "text",
        "plaintext",
        "bash",
        "sh",
        "shell",
        "zsh",
        "console",
        "python",
        "py",
        "ipython",
        "rust",
        "rs",
        "javascript",
        "js",
        "jsx",
        "typescript",
        "ts",
        "tsx",
        "json",
        "jsonc",
        "yaml",
        "yml",
        "toml",
        "ini",
        "html",
        "xml",
        "svg",
        "css",
        "scss",
        "sass",
        "less",
        "go",
        "java",
        "kotlin",
        "swift",
        "c",
        "h",
        "cpp",
        "cxx",
        "cc",
        "hpp",
        "hxx",
        "csharp",
        "cs",
        "ruby",
        "rb",
        "php",
        "sql",
        "diff",
        "patch",
        "dockerfile",
        "docker",
        "makefile",
        "make",
        "cmake",
        "markdown",
        "md",
        "rst",
        "tex",
        "perl",
        "lua",
        "r",
        "scala",
        "groovy",
        "dart",
        "elixir",
        "ex",
        "erlang",
        "erl",
        "haskell",
        "hs",
        "powershell",
        "ps1",
        "vim",
        "vue",
        "svelte",
    }
)


def is_known_language(name: str) -> bool:
    return name.lower() in KNOWN_LANGUAGES


__all__ = ["KNOWN_LANGUAGES", "is_known_language"]
