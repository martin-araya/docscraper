"""Integration tests for the API against a real Robyn server.

This package spins up a real Robyn subprocess (via the
``docscraper serve`` CLI), waits for it to become healthy, and
exercises the HTTP API end-to-end. The TestClient-based unit
tests in ``tests/unit/api/`` cover handler logic; these tests
validate the full pipeline (CLI + config + middleware + subprocess
+ sockets) which the TestClient skips (``after_request`` is
short-circuited in TestClient).
"""

from ._server import RealServer, real_server

__all__ = ["RealServer", "real_server"]
