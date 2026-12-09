# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A Home Assistant custom integration (HACS, domain `lynkco`) for the Lynk & Co 01 (pre-2025 facelift, EU models). All code lives in `custom_components/lynkco/`. It talks to Lynk & Co's cloud APIs (`*.aion.connectedcar.cloud`, `login.lynkco.com`) by mimicking the iOS app.

## Tooling

There is no build step or dependency file, and only one test (needs `homeassistant` installed): `python -m tests.test_expected_state_monitor` from the repo root. Checks available:

- Lint: `flake8` (config in `.flake8`, max line length 140). A `.ruff_cache` exists, so `ruff check` is also used locally.
- Types: Pyright/Pylance via `pyrightconfig.json` (`reportIncompatibleVariableOverride` is disabled on purpose — HA entity base classes use `cached_property` while integrations override with `@property`).
- CI (`.github/workflows/`): HACS validation and `hassfest` on every push/PR. These are the real gate.

Manual testing means copying `custom_components/lynkco` into a Home Assistant config dir and restarting HA; there's no local harness.

## Release process

- Version lives in `custom_components/lynkco/manifest.json`. A push to `main` or `beta` touching that file creates the `v<version>` tag and GitHub release.
- Beta channel: versions ending in `aN`/`bN`/`rcN` (e.g. `1.11.0b1`) are published as GitHub pre-releases, which HACS only offers to users with "Show beta versions" on. Ship betas from the `beta` branch (the workflow refuses a stable version there); release the final version from `main`.
- The release body comes from `release-notes`: line 1 must be the version (a PR check compares it to `manifest.json`), the rest is the body. Update both together when bumping.
- Edit UI strings in `strings.json` only; a PR workflow copies it to `translations/en.json`. If committing directly to `main`, sync `translations/en.json` yourself.

## Architecture

**Setup (`__init__.py`)**: each config entry gets a dict in `hass.data[DOMAIN][entry_id]` holding the VIN, a `DataUpdateCoordinator`, the last fetched data (`DATA_STORED_DATA`), a force-update flag, and an `ExpectedStateMonitor`. Services are registered globally per domain (re-registered on options change) and close over that entry's VIN. Platforms: `sensor`, `binary_sensor`, `lock`, `device_tracker`.

**Data refresh**: `update_data` fetches `vehicle_record` and `vehicle_shadow` in parallel (`data_fetcher.py`), then reverse-geocodes the position, and merges everything into one dict that is the coordinator's `data`. Poll interval is min 60 min (default 240). During configurable "dark hours" automatic polls return cached data unless `DATA_IS_FORCE_UPDATE` is set — `remote_control_manager.force_update_data` sets that flag and requests a refresh. Fetch failures return the previous cached data rather than raising.

**Auth (`token_manager.py`, `login_flow.py`, `config_flow.py`)**: tokens are not in the config entry; they're in an HA `Store` (`lynkco_tokens`) shared across entries. Chain: B2C refresh token → access token → `validate-session` → **CCC token**, which is the bearer for all vehicle APIs. `get_ccc_token` refreshes under a module-level lock when the JWT is expired; missing/failed refresh raises `ConfigEntryAuthFailed` to trigger HA reauth. Remote commands also need a `userId` (cached in the same store). Config flow offers "redirect login" (user pastes the auth code/URL back, PKCE — the one that actually works) and "direct login" (email/password + 2FA, broken by a CAPTCHA, kept as legacy).

**Remote commands (`remote_control_manager.py`)**: thin POST wrappers per action (climate, lock, engine, honk/flash). Service handlers in `__init__.py` first call `ExpectedStateMonitor.expect_state(...)`, which runs a background loop that force-refreshes with backoff (5s → 30s) until the expected state appears or 3 minutes pass, so the UI catches up after a command.

**Entities**: `sensors/*.py` each export `create_sensors(coordinator, vin)` returning `LynkCoSensor` instances (`sensors/lynk_co_sensor.py`), which read a dotted path (e.g. `vehicle_record.battery.chargeLevel`) out of coordinator data with optional `state_mapping`. To add a sensor, add an entry to the relevant module; new modules must be added to `sensor.py`. All entities subclass `LynkCoEntity` (`entity.py`: device info, `has_entity_name`, path lookup). `unique_id` is `{vin}_{name}` where `name` is the *historical* name (e.g. "Lynk & Co Battery"); never change it, change the shown name via `display_name=` instead. Use the `diagnostic()` / `updated_at()` helpers for raw-status and timestamp sensors (hidden by default). Binary sensors (`binary_sensor.py`) take an `is_on_fn` mapping raw API values to on/off/unknown. `entities.md` is generated from the entity definitions; keep it in sync.

## Conventions

- Raw `aiohttp.ClientSession` with `ssl=False` per request (not HA's shared session); keep consistent unless refactoring all callers.
- Service schemas/descriptions are in `services.yaml`; constants and service names in `const.py`.
