import logging
from datetime import datetime, timedelta

from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.event import async_track_time_interval

DOMAIN = "ha_jellyfin_airdate_calendar"
_LOGGER = logging.getLogger(__name__)

def _run_every_10_seconds(now: datetime) -> None:
    _LOGGER.info("Running every 10 seconds at %s", now)

async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    _LOGGER.info("Setting up %s", DOMAIN)

    async_track_time_interval(
        hass,
        _run_every_10_seconds,
        timedelta(seconds=10),
    )

    return True