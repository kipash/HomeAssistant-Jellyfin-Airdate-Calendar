import logging
from datetime import datetime, timedelta

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.event import async_track_time_interval

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)


def _run_every_10_seconds(now: datetime) -> None:
    _LOGGER.info("Running every 10 seconds at %s", now)


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    _LOGGER.info("Setting up %s from YAML config", DOMAIN)
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    jellyfin_url = entry.data.get("jellyfin_url", "not set")
    _LOGGER.info("Setting up %s with config entry %s", DOMAIN, jellyfin_url)

    async_track_time_interval(
        hass,
        _run_every_10_seconds,
        timedelta(seconds=10),
    )

    return True