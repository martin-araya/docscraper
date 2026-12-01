"""Frontend contract integration tests (Fase 45).

The contract test parses every ``bash`` fenced block in
``docs/frontend-contract.md`` and executes it against a real Robyn
server (the :class:`tests.integration.api._server.real_server`
fixture). Each block may carry inline ``# expect: ...`` assertions
that pin status code, headers, JSON fields, and streaming behaviour.

Sister test ``test_contract_completeness.py`` enforces that every
non-infrastructure route in the live app appears in the
``SCREENS`` catalog of the contract doc, so the document can't
silently lose coverage of an endpoint.
"""
