"""Helpers for registering routes on a SubRouter and including it on the app.

Robyn's :func:`Robyn.include_router` only merges routes that are
already on the :class:`SubRouter` at the time of the call. The
``@subrouter.get(...)`` decorator adds the route to the SubRouter
*after* the decorator runs, so calling ``include_router`` first and
then decorating produces a SubRouter that the parent never sees.

The :func:`make_router` helper returns a tuple ``(router, include)``
where ``include`` is a callable the install function invokes at the
end (after every decorator has been evaluated). This keeps the
``@router.get(...)`` syntax and still produces a correctly populated
parent route list at the end of ``install``.

Usage::

    def install(app, settings):
        v1, include_v1 = make_router(app, prefix="/v1")

        @v1.get("/runs", openapi_tags=["runs"], openapi_name="list_runs", status_code=200)
        def _list_runs() -> ...: ...

        include_v1()  # include AFTER every decorator has run
"""

from __future__ import annotations

from collections.abc import Callable

from robyn import Robyn, SubRouter


def make_router(
    app: Robyn,
    *,
    prefix: str,
    tags: list[str] | None = None,
) -> tuple[SubRouter, Callable[[], None]]:
    """Return ``(router, include)``; ``include()`` must be called after
    all ``@router.<method>(...)`` decorators have run.
    """
    router = SubRouter(prefix=prefix, tags=tags)
    included = False

    def _include() -> None:
        nonlocal included
        if included:
            return
        app.include_router(router)
        included = True

    return router, _include


__all__ = ["make_router"]
