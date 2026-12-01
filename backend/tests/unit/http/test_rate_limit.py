"""Tests for the per-host rate limiter."""

from __future__ import annotations

import asyncio
import time

import pytest

from docscraper.http.rate_limit import RateLimiter


def test_default_delay_applied() -> None:
    rl = RateLimiter(default_delay_s=0.05)
    assert rl.delay_for("example.com") == 0.05


def test_per_host_override() -> None:
    rl = RateLimiter(default_delay_s=1.0)
    rl.set_delay("example.com", 0.01)
    assert rl.delay_for("example.com") == 0.01
    assert rl.delay_for("other.com") == 1.0


async def test_for_host_enforces_minimum_interval() -> None:
    rl = RateLimiter(default_delay_s=0.1)
    t0 = time.perf_counter()
    async with rl.for_host("a.example"):
        pass
    async with rl.for_host("a.example"):
        pass
    elapsed = time.perf_counter() - t0
    assert elapsed >= 0.1


async def test_different_hosts_run_in_parallel() -> None:
    rl = RateLimiter(default_delay_s=0.1)
    t0 = time.perf_counter()
    async with rl.for_host("a.example"):
        pass
    async with rl.for_host("b.example"):
        pass
    elapsed = time.perf_counter() - t0
    # Less than 0.1 + 0.1 = 0.2 if serialised
    assert elapsed < 0.18


async def test_no_delay_when_default_zero() -> None:
    rl = RateLimiter(default_delay_s=0.0)
    t0 = time.perf_counter()
    async with rl.for_host("a"):
        pass
    async with rl.for_host("a"):
        pass
    assert time.perf_counter() - t0 < 0.05


def test_delay_for_uppercases_host() -> None:
    rl = RateLimiter(default_delay_s=1.0)
    rl.set_delay("example.com", 0.5)
    assert rl.delay_for("EXAMPLE.COM") == 0.5
