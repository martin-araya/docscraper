"""Mintlify OpenAPI markdown cleanup and language inference."""

from __future__ import annotations

from pathlib import Path

from docscraper.convert.mintlify import infer_language_from_content, postprocess_mintlify_markdown


def test_infer_language_from_tab_label() -> None:
    lines = ["curl --request POST \\"]
    assert infer_language_from_content(lines, tab_label="cURL") == "bash"
    assert infer_language_from_content(["import requests"], tab_label="Python") == "python"


def test_infer_language_from_content_heuristics() -> None:
    assert infer_language_from_content(['{"error": {"code": 400}}']) == "json"
    assert infer_language_from_content(["const x = 1;", "fetch('https://example.com')"]) == "javascript"


def test_infer_language_from_import_heuristics() -> None:
    assert infer_language_from_content(["from polar.v2026_04 import Polar"]) == "python"
    assert infer_language_from_content(["import os", "import sys"]) == "python"
    assert infer_language_from_content(['import { createPolar } from "@polar-sh/sdk";']) == "javascript"
    assert infer_language_from_content(["import type { Foo } from './foo';"]) == "typescript"


def test_infer_language_from_shell_prefixes() -> None:
    assert infer_language_from_content(["export POLAR_BENEFIT_ID=$(polar benefits create)"]) == "bash"
    assert infer_language_from_content(["pnpm install"]) == "bash"
    assert infer_language_from_content(["docker compose up -d"]) == "bash"
    assert infer_language_from_content(["polar auth login --sandbox"]) == "bash"
    assert infer_language_from_content(["polar config draft"]) == "bash"
    assert infer_language_from_content(['echo "TOKEN=$(polar auth token)" >> .env.local']) == "bash"


def test_infer_language_from_sdk_snippets() -> None:
    assert infer_language_from_content(["checkout = polar.checkouts.create("]) == "python"
    assert infer_language_from_content(["state = polar.customers.get_state_external('user_123')"]) == "python"
    assert infer_language_from_content(["await polar.subscriptions.update(id, {"]) == "javascript"
    assert infer_language_from_content(["use Illuminate\\Http\\Request;"]) == "php"
    assert infer_language_from_content(["$user = User::find(1);"]) == "php"
    assert infer_language_from_content(["Route::get('/subscribe', fn () => 1);"]) == "php"


def test_infer_language_from_object_literals() -> None:
    assert infer_language_from_content(['{"id": "123"}']) == "json"
    assert infer_language_from_content(["{\n  product_id: productId,\n}"]) == "javascript"


def test_infer_language_from_loops_and_cli_tools() -> None:
    assert infer_language_from_content(["bun add @polar-sh/checkout"]) == "bash"
    assert (
        infer_language_from_content(["for await (const sub of polar.subscriptions.iterList()) {"])
        == "javascript"
    )
    assert (
        infer_language_from_content(["for subscription in polar.subscriptions.iter_list(id):"])
        == "python"
    )
    assert (
        infer_language_from_content(
            ["# Install Polar CLI", "curl -fsSL https://polar.sh/install.sh | bash"]
        )
        == "bash"
    )
    assert (
        infer_language_from_content(["if ($user->subscription()->onGracePeriod()) {"]) == "php"
    )
    assert infer_language_from_content(["<?php", "$ch = curl_init();"]) == "php"


def test_postprocess_dedupes_openapi_playground_repeat() -> None:
    """Second playground copy starts with Mintlify breadcrumb segments."""
    sample = """Submit an Extractions request

```text
{"error": {"code": 400}}
```

POST
/
api
/
alpha
/
extractions
Submit an Extractions request

```text
curl --request POST
```
"""
    out = postprocess_mintlify_markdown(sample)
    assert out.count("Submit an Extractions request") == 1
    assert "curl --request POST" not in out


def test_postprocess_strips_empty_heading_anchor_links() -> None:
    out = postprocess_mintlify_markdown("Title\n\n## [](#endpoints)Endpoints\n")
    assert "[](#endpoints)" not in out
    assert "## Endpoints" in out


def test_postprocess_preserves_existing_fence_closings() -> None:
    md = "Title\n\n```python\nprint(1)\n```\n\n```text\nconst x = 1;\n```\n"
    out = postprocess_mintlify_markdown(md)
    assert "```python" in out
    assert "```javascript" in out
    assert "```text" not in out
    assert out.count("```") % 2 == 0


def test_postprocess_retags_empty_language_fence() -> None:
    md = "Title\n\n```\nconst x = 1;\n```\n"
    out = postprocess_mintlify_markdown(md)
    assert "```javascript" in out
    assert out.count("```") % 2 == 0


def test_real_extractions_fixture_half_size_if_present() -> None:
    path = Path(
        "out/openrouter-api-ref/api/api-reference/alphaextractions/submit-an-extractions-request.md"
    )
    if not path.is_file():
        return
    raw = path.read_text(encoding="utf-8")
    cleaned = postprocess_mintlify_markdown(raw)
    assert cleaned.count("Submit an Extractions request") == 1
    assert "```bash" in cleaned
    assert "```json" in cleaned
