"""Run from repo root: python -m tests.test_token_manager (or pytest)."""
import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from homeassistant.exceptions import ConfigEntryAuthFailed

from custom_components.lynkco import token_manager
from custom_components.lynkco.const import DOMAIN, STORAGE_REFRESH_TOKEN_KEY, STORAGE_TOKEN_KEY


class FakeSession:
    """Stands in for both the aiohttp session and the token endpoint's response."""

    def __init__(self, status):
        self.status = status

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    def post(self, *_, **__):
        return self

    async def text(self):
        return '{"error":"invalid_grant"}'


def refresh(status):
    store = SimpleNamespace(async_load=AsyncMock(return_value={STORAGE_REFRESH_TOKEN_KEY: "rt"}), async_save=AsyncMock())
    hass = SimpleNamespace(data={DOMAIN: {STORAGE_TOKEN_KEY: store}})
    fake_aiohttp = SimpleNamespace(ClientSession=lambda **_: FakeSession(status), TCPConnector=lambda **_: None)
    with patch.object(token_manager, "aiohttp", fake_aiohttp):
        return asyncio.run(token_manager.refresh_tokens(hass))


def test_rejected_refresh_token_starts_reauth():
    try:
        refresh(400)  # B2C invalid_grant: refresh token expired or revoked
    except ConfigEntryAuthFailed:
        pass
    else:
        raise AssertionError("a rejected refresh token must raise ConfigEntryAuthFailed")
    assert refresh(503) is None  # transient: no reauth, callers keep cached data


if __name__ == "__main__":
    test_rejected_refresh_token_starts_reauth()
    print("ok")
