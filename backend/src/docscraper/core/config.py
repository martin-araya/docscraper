"""Application settings backed by pydantic-settings.

This module is part of the ``core`` package and must not import Robyn,
httpx, selectolax, playwright or any other heavy runtime dependency.

Configuration is loaded in this order (later sources win):

1. ``Settings.__init__`` arguments
2. ``.env`` file
3. Environment variables prefixed with ``DOCSCRAPER_``
4. YAML file at the path selected by :class:`DocscraperYamlConfigSettingsSource`
   (``DOCSCRAPER_CONFIG_PATH`` env, then ``./configs/docscraper.yaml``)
"""

from __future__ import annotations

import os
from enum import Enum
from functools import lru_cache
from pathlib import Path
from typing import Any, Literal

from pydantic import Field, model_validator
from pydantic_settings import (
    BaseSettings,
    PydanticBaseSettingsSource,
    SettingsConfigDict,
    YamlConfigSettingsSource,
)

from docscraper import __version__
from docscraper.core.errors import ConfigError


class LogFormat(str, Enum):
    JSON = "json"
    CONSOLE = "console"


_DEFAULT_CONFIG_PATH = Path("./configs/docscraper.yaml")


class DocscraperYamlConfigSettingsSource(YamlConfigSettingsSource):
    """YAML source that resolves its file from the ``DOCSCRAPER_CONFIG_PATH`` env.

    Falls back to ``./configs/docscraper.yaml`` if the env var is unset.
    A missing file is not an error: the source simply yields nothing.
    """

    @staticmethod
    def _resolve_path() -> Path | None:
        env_path = os.environ.get("DOCSCRAPER_CONFIG_PATH")
        if env_path:
            return Path(env_path)
        default = _DEFAULT_CONFIG_PATH
        if default.exists():
            return default
        return None

    def __init__(self, settings_cls: type[BaseSettings]) -> None:
        path = self._resolve_path()
        super().__init__(
            settings_cls=settings_cls,
            yaml_file=path or Path("./.does-not-exist.yaml"),
        )

    def get_field_value(self, *args: Any, **kwargs: Any) -> Any:
        # Avoid reading the file at instantiation: defer to the underlying
        # implementation which only opens the file when a field is looked up.
        return super().get_field_value(*args, **kwargs)


class Settings(BaseSettings):
    """Top-level application settings."""

    model_config = SettingsConfigDict(
        env_prefix="DOCSCRAPER_",
        env_nested_delimiter="__",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # --- paths ---
    data_dir: Path = Path("./.data")
    db_path: Path = Path("./.data/docscraper.sqlite")
    output_dir: Path = Path("./out")
    error_samples_dir: Path = Path("./out/_errors")
    # --- error capture (Fase 40) ---
    error_sample_max_bytes: int = 256 * 1024
    error_sample_retention_days: int = 30
    config_dir: Path = Path("./configs")

    # --- export targets ---
    # Obsidian export writes notes straight into this vault (a local
    # directory). ``obsidian_subdir`` keeps docscraper notes in their
    # own subtree so a re-export never touches the user's notes.
    obsidian_vault_path: Path | None = None
    obsidian_subdir: str = "docscraper"

    # --- logging ---
    log_level: str = "INFO"
    log_format: LogFormat = LogFormat.JSON

    # --- http ---
    http_user_agent: str = f"docscraper/{__version__} (+https://github.com/local/docscraper)"
    http_timeout_seconds: float = 30.0
    http_max_connections: int = 50
    # Phase 29 B.4: per-host concurrency cap for the token-bucket
    # rate limiter. Default 4 is a conservative value that respects
    # most CDNs while still allowing meaningful parallelism.
    http_concurrent_per_host: int = 4
    # Cross-OS SSL/TLS certificate verification
    http_verify_ssl: bool = True
    http_ca_bundle: str | None = None

    # --- converter backend (Phase 30, default changed in Phase 47) ---
    # ``auto`` picks the Rust wheel (docscraper_html2md) when available
    # and falls back to the Python state machine otherwise. ``rust``
    # forces Rust (raises if the wheel is missing). ``python`` forces
    # the Python backend. Default is ``python`` until the differential
    # test against the Rust backend passes with a ceiling of 0 — see
    # ``docs/decisions.md`` (Fase 47) and ``docs/rust-parity.md``.
    convert_backend: Literal["auto", "python", "rust"] = "python"

    # --- render / Playwright (Phase 31) ---
    # ``None`` triggers auto-sizing in :func:`RenderConfig.from_settings`
    # based on host CPUs and available RAM.
    render_max_pages: int | None = None
    render_memory_per_page_mb: int = 256
    render_recycle_after_requests: int = 100
    render_recycle_after_bytes: int = 50 * 1024 * 1024
    render_queue_priority: bool = True
    render_spa_starvation_threshold_s: float = 30.0

    # --- crawl courtesy ---
    crawl_delay_default_seconds: float = 1.0
    robots_cache_seconds: int = 3600

    # --- api ---
    api_host: str = "127.0.0.1"
    api_port: int = 8080
    api_workers: int = 1
    api_processes: int = 1
    api_token: str | None = None
    # --- CORS (Fase 38) ---
    cors_origins: list[str] = Field(
        default_factory=lambda: [
            "http://localhost:3000",
            "http://127.0.0.1:3000",
        ],
    )
    cors_allow_credentials: bool = False
    cors_allow_methods: list[str] = Field(
        default_factory=lambda: [
            "GET",
            "POST",
            "PUT",
            "PATCH",
            "DELETE",
            "OPTIONS",
        ],
    )
    cors_allow_headers: list[str] = Field(
        default_factory=lambda: [
            "Authorization",
            "Content-Type",
            "X-Request-ID",
            "Last-Event-ID",
        ],
    )
    cors_expose_headers: list[str] = Field(
        default_factory=lambda: [
            "X-Request-ID",
            "Retry-After",
        ],
    )
    cors_max_age_seconds: int = 600
    # --- stream tokens for SSE (Fase 38) ---
    stream_token_ttl_seconds: int = 60
    stream_token_secret: str | None = None
    # --- api safety (Fase 25) ---
    api_max_body_bytes: int = 1_048_576
    api_rate_limit_per_minute: int = 120
    # --- api streaming (Fase 23) ---
    api_sse_heartbeat_seconds: float = 5.0
    api_sse_idle_sleep_seconds: float = 1.0
    # --- api pages search (Fase 24) ---
    api_pages_fts_enabled: bool = True
    api_pages_max_limit: int = 500

    # --- notion (Fases 32-34) ---
    notion_token: str | None = None
    notion_database_id: str | None = None
    notion_parent_page_id: str | None = None
    # JSON-encoded ``{"tech": "page_id"}`` map for per-tech parent overrides.
    notion_per_tech_parent: dict[str, str] = Field(default_factory=dict)
    notion_api_version: str = "2026-03-11"
    notion_concurrent_requests: int = 3
    notion_max_blocks_per_request: int = 100
    notion_max_rich_text_length: int = 1900
    notion_zip_chunk_size: int = 64 * 1024
    notion_retry_max: int = 5
    notion_retry_initial_delay_ms: int = 1000
    notion_retry_max_delay_ms: int = 60_000
    notion_async_poll_seconds: float = 1.0

    # --- debug ---
    debug: bool = False

    # --- config file path override ---
    config_path: Path | None = None

    @model_validator(mode="after")
    def _validate_cors(self) -> Settings:
        # Lazy import: ``core`` must not import Robyn (per Fase 2
        # contract). ``cors.normalize_origin`` only uses stdlib, so
        # this stays safe.
        from docscraper.core.cors import normalize_origin

        # ``*`` is only safe when credentials are off (the spec
        # forbids ``*`` with credentials). Reject the unsafe
        # combination early.
        if "*" in self.cors_origins and self.cors_allow_credentials:
            raise ConfigError(
                "cors_allow_credentials=True cannot be combined with '*' in cors_origins",
                context={
                    "cors_origins": list(self.cors_origins),
                    "cors_allow_credentials": self.cors_allow_credentials,
                },
            )
        # Normalise every origin so config (with or without trailing
        # slash, mixed case) always matches the wire value.
        normalised: list[str] = []
        for origin in self.cors_origins:
            if origin == "*":
                normalised.append("*")
                continue
            canon = normalize_origin(origin)
            if canon is None:
                raise ConfigError(
                    f"invalid CORS origin: {origin!r}",
                    context={"origin": origin},
                )
            normalised.append(canon)
        # Deduplicate while preserving order.
        seen: set[str] = set()
        deduped: list[str] = []
        for origin in normalised:
            if origin in seen:
                continue
            seen.add(origin)
            deduped.append(origin)
        self.cors_origins = deduped
        return self

    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls: type[BaseSettings],
        init_settings: PydanticBaseSettingsSource,
        env_settings: PydanticBaseSettingsSource,
        dotenv_settings: PydanticBaseSettingsSource,
        file_secret_settings: PydanticBaseSettingsSource,
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        return (
            init_settings,
            env_settings,
            dotenv_settings,
            file_secret_settings,
            DocscraperYamlConfigSettingsSource(settings_cls),
        )

    def ensure_paths(self) -> None:
        """Create directories required by the settings (idempotent).

        Raises :class:`ConfigError` if a path cannot be created.
        """
        for path in (self.data_dir, self.output_dir, self.error_samples_dir, self.config_dir):
            try:
                path.mkdir(parents=True, exist_ok=True)
            except OSError as exc:
                raise ConfigError(
                    f"cannot create directory {path}",
                    context={"path": str(path), "errno": exc.errno},
                ) from exc


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a memoized :class:`Settings` instance.

    Use :func:`reset_settings_cache` from tests to force a reload.
    """
    return Settings()


def reset_settings_cache() -> None:
    """Clear the :func:`get_settings` cache (test helper)."""
    clear = getattr(get_settings, "cache_clear", None)
    if clear is not None:
        clear()


def load_settings(**overrides: Any) -> Settings:
    """Return a fresh ``Settings`` with the given field overrides applied.

    Bypasses the :func:`get_settings` cache. Used by tests and by code paths
    that need an ad-hoc configuration (e.g. a worker reading a job payload).
    """
    return Settings(**overrides)


__all__ = [
    "LogFormat",
    "Settings",
    "get_settings",
    "reset_settings_cache",
    "load_settings",
]
