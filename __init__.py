import logging

from homeassistant.core import HomeAssistant

DOMAIN = "ha_jellyfin_airdate_calendar"
_LOGGER = logging.getLogger(__name__)


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    _LOGGER.warning("Logger name: %s", __name__)
    _LOGGER.error("Setting up %s", DOMAIN)
    return True