# Reporte de cierre del Bloque K

> Generado por el subagente verificador en Fase 46. Commit `7d997b7` · 2026-10-12T02:02:26+00:00

## Estado: ✅ PASS

- **Criterio de aceptación (ROADMAP.md):** *sin hallazgos críticos abiertos*
- **Total checks:** 46 (pass: 46, fail: 0, skipped: 0)
- **Hallazgos críticos:** 0 · **mayores:** 0 · **menores:** 0

## Tabla de checks por categoría

| Categoría | Check | Severidad | Resultado | Detalle |
|-----------|-------|-----------|-----------|---------|
| test_cors | `test_preflight_allowed_origin_returns_204[http://localhost:3000]` | critical | passed |  |
| test_cors | `test_preflight_allowed_origin_returns_204[http://127.0.0.1:3000]` | critical | passed |  |
| test_cors | `test_preflight_disallowed_origin_returns_403_without_cors_headers[http://evil.example]` | critical | passed |  |
| test_cors | `test_preflight_disallowed_origin_returns_403_without_cors_headers[http://attacker.com]` | critical | passed |  |
| test_cors | `test_preflight_disallowed_origin_returns_403_without_cors_headers[null]` | critical | passed |  |
| test_cors | `test_actual_request_disallowed_origin_has_no_cors_headers[http://evil.example]` | critical | passed |  |
| test_cors | `test_actual_request_disallowed_origin_has_no_cors_headers[http://attacker.com]` | critical | passed |  |
| test_cors | `test_actual_request_disallowed_origin_has_no_cors_headers[null]` | critical | passed |  |
| test_cors | `test_actual_request_allowed_origin_exposes_acao[http://localhost:3000]` | critical | passed |  |
| test_cors | `test_actual_request_allowed_origin_exposes_acao[http://127.0.0.1:3000]` | critical | passed |  |
| test_cors | `test_health_endpoint_has_no_cors_restrictions` | critical | passed |  |
| test_documentation_completeness | `test_every_inventory_route_is_in_screens` | major | passed |  |
| test_documentation_completeness | `test_every_inventory_route_is_in_openapi` | major | passed |  |
| test_documentation_completeness | `test_every_screen_entry_exists_in_inventory_and_openapi` | major | passed |  |
| test_documentation_completeness | `test_no_orphan_routes_in_openapi` | major | passed |  |
| test_errors_api | `test_seed_error_creates_row[api]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[client]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[config]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[conflict]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[convert]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[discover]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[extract]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[internal]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[link]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[network]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[not_found]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[notion]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[quality]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[rate_limited]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[render]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[robots]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[timeout]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[upstream]` | critical | passed |  |
| test_errors_api | `test_seed_error_creates_row[validation]` | critical | passed |  |
| test_errors_api | `test_fingerprint_is_stable_across_seeds` | critical | passed |  |
| test_errors_api | `test_sample_is_stored_and_truncated` | critical | passed |  |
| test_errors_api | `test_error_stats_returns_all_categories` | major | passed |  |
| test_errors_api | `test_severity_warning_for_4xx_category` | major | passed |  |
| test_frontend_contract_parity | `test_frontend_contract_curl_blocks_still_pass` | critical | passed |  |
| test_hardening | `test_secret_does_not_leak_to_log` | critical | passed |  |
| test_hardening | `test_body_limit_returns_413` | critical | passed |  |
| test_hardening | `test_debug_false_keeps_stack_traces_out` | critical | passed |  |
| test_hardening | `test_rate_limit_returns_429_with_retry_after` | critical | passed |  |
| test_hardening | `test_cors_credentials_with_wildcard_is_rejected` | major | passed |  |
| test_meta_vs_docker | `test_compose_api_port_matches_settings_default` | major | passed |  |
| test_meta_vs_docker | `test_compose_cors_origins_are_reachable` | major | passed |  |

## Hallazgos críticos

_Ninguno._ ✅

## Hallazgos mayores

_Ninguno._

## Hallazgos menores

_Ninguno._

## Apéndice: cómo reproducir

```bash
# Regenera el reporte desde el JUnit XML:
python tests/scripts/render_block_k_report.py \
    --from-junit docs/.block-k-report.xml

# O end-to-end (corre la suite + render):
just block-k-check
```

## Caveats

- El reporte se regenera desde la salida de pytest; editar a mano se sobrescribe en el próximo `just block-k-check`.
- El "subagente verificador" del enunciado se interpreta como una suite automatizada reproducible (este reporte es la salida). Un subagente LLM puede complementar leyendo este archivo y emitiendo un veredicto cualitativo, pero la fuente de verdad es la suite.
- El endpoint `/v1/_dev/*` solo se monta con el triple guard (`DOCSCRAPER_BLOCK_K_SEED=1` + `debug=True` + `api_host` loopback); está documentado y excluido del inventario de frontend.

