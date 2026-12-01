"""Robyn HTTP API (control plane). Filled in Bloque G (Fases 20-27) and Bloque K.

The :mod:`docscraper.api` package is the only place in the codebase
that may import Robyn. The core package explicitly forbids it (see
``docscraper.core.__init__``). Routes and middleware live in
submodules; ``create_app`` returns a fresh ``Robyn`` instance per
call so that no business state is shared between processes.
"""

from docscraper.api.app import create_app

__all__ = ["create_app"]
