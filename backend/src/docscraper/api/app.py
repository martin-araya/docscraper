"""The docscraper Robyn application factory (Phase 20-22 + Fase 43).

``create_app(settings)`` returns a fresh :class:`robyn.Robyn` app,
wired with the docscraper middleware, exception handler, routes, and
the Robyn-native OpenAPI metadata (Fase 43).

Each call returns a NEW app instance — no business state lives at
module level. The Robyn process model is one Robyn process per
``create_app`` call; the process owns its own SQLite connection and
its own ``HttpClient`` instances.

OpenAPI integration (Fase 43)
-----------------------------
The :class:`robyn.openapi.OpenAPI` object is constructed with the
project's title, version, description, contact and license. The
``bearerAuth`` security scheme is registered via
:func:`OpenAPI.add_security_scheme` so Swagger UI's *Authorize*
button works without the ``configure_authentication`` machinery
(auth is enforced by the project's own middleware in
:mod:`docscraper.api.middleware`).

Every handler in :mod:`docscraper.api.routes` is decorated with
``openapi_tags``, ``openapi_name``, ``status_code``,
``response_model`` and ``responses`` so the spec Robyn renders is
fully typed. ``/openapi.json`` and ``/docs`` are registered
automatically when ``app.start()`` runs; for the in-process
``TestClient`` we call ``app._add_openapi_routes(auth_required=False)``
explicitly so contract tests work without a real server.
"""

from __future__ import annotations

from robyn import Robyn
from robyn.openapi import Contact, License, OpenAPI, OpenAPIInfo

from docscraper import __version__
from docscraper.api.middleware import (
    install_exception_handler,
    install_middleware,
)
from docscraper.core.config import Settings


def build_openapi_object() -> OpenAPI:
    """Build the project-wide :class:`OpenAPI` configuration.

    Kept as a free function so tests can introspect the spec
    without constructing a :class:`Robyn` app first.
    """
    openapi = OpenAPI(
        info=OpenAPIInfo(
            title="docscraper API",
            version=__version__,
            description=(
                "docscraper control plane: discover, fetch, clean and "
                "convert technical documentation to Markdown and export it "
                "to Notion. Swagger UI is available at ``/docs``; the spec "
                "is regenerated from the live app via ``just docs``."
            ),
            contact=Contact(name="docscraper"),
            license=License(
                name="PolyForm Noncommercial 1.0.0",
                url="https://polyformproject.org/licenses/noncommercial/1.0.0",
            ),
        ),
    )
    # Bearer auth is enforced by the docscraper middleware (see
    # :mod:`docscraper.api.middleware`). The security scheme below
    # exists so Swagger UI's *Authorize* button works for hand-testing
    # the spec; the spec keys the scheme as ``bearerAuth`` to match the
    # OpenAPI 3.0 convention.
    openapi.add_security_scheme(
        "bearerAuth",
        {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "opaque",
        },
    )
    return openapi


def create_app(settings: Settings, *, include_openapi: bool | None = None) -> Robyn:
    """Build a fresh Robyn app wired with the docscraper middleware and routes.

    The returned app is a new instance per call. This is deliberate:
    per the Fase 27 guidance, no business state lives in process
    memory, and each Robyn worker process builds its own app at
    startup.

    ``include_openapi`` controls whether the app registers
    ``/openapi.json`` and ``/docs`` at construction time:

    * ``None`` (default) — auto-detect: register only when the
      process is *not* about to call ``app.start()``. The detection
      is done by checking the ``DOCSCRAPER_OPENAPI_AT_START``
      env var (set by the CLI) or by inspecting the Robyn config
      when the env var is missing.
    * ``True`` — always register. Use this from the in-process
      ``TestClient`` (which never calls ``start()``).
    * ``False`` — never register. The CLI's ``serve`` command sets
      this so ``app.start()`` does the registration itself.

    The double-registration guard (Robyn raises
    ``ValueError: Route already exists`` when both happen) lives
    inside Robyn, so this function is the right place to make the
    decision.
    """
    import os

    if include_openapi is None:
        # Heuristic: the CLI sets DOCSCRAPER_OPENAPI_AT_START=1
        # before calling start(). When that flag is missing (i.e.
        # tests), we register up-front so the TestClient sees the
        # spec.
        include_openapi = os.environ.get("DOCSCRAPER_OPENAPI_AT_START") != "1"

    openapi = build_openapi_object()
    app = Robyn(__file__, openapi=openapi)
    # Fase 48: warn (or abort, when api_processes>1) if the server
    # is about to start without a stable stream-token signing key.
    # The CLI catches the abort; here we just emit the WARNING in
    # single-process mode and let ``app.start()`` proceed.
    from docscraper.api.security import check_stream_signing_key

    try:
        check_stream_signing_key(settings)
    except Exception:
        # In multi-process mode the CLI aborts before us, so any
        # exception here is a programmer error. Re-raise.
        raise
    install_middleware(app, settings)
    install_exception_handler(app, settings)
    # Routes are installed last so their handlers can read the
    # request-id set by ``before_request``.
    from docscraper.api.routes import install as install_routes

    install_routes(app, settings)
    if include_openapi:
        # The TestClient doesn't call start, so we wire the routes
        # manually here (public; auth not required so the spec is
        # browsable). For production (CLI ``serve``) we set
        # ``DOCSCRAPER_OPENAPI_AT_START=1`` and skip this so
        # ``app.start()`` does the registration exactly once.
        app._add_openapi_routes(auth_required=False)
    return app


__all__ = ["build_openapi_object", "create_app"]
