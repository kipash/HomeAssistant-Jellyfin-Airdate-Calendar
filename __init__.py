import logging
from .const import DOMAIN
from datetime import datetime, timedelta
from homeassistant.core import HomeAssistant, callback
from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers.event import async_track_time_interval

_LOGGER = logging.getLogger(__name__)

def _run_every_10_seconds(now: datetime) -> None:
    _LOGGER.info("Running every 10 seconds at %s", now)

async def async_setup(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    _LOGGER.info("Setting up %s with config entry %s", DOMAIN, entry.data.get("jellyfin_url"))

    async_track_time_interval(
        hass,
        _run_every_10_seconds,
        timedelta(seconds=10),
    )

    return True