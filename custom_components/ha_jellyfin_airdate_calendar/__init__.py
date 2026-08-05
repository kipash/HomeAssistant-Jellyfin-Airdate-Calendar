import logging

from homeassistant.core import HomeAssistant

DOMAIN = "ha_jellyfin_airdate_calendar"
_LOGGER = logging.getLogger(__name__)


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    _LOGGER.info("Setting up %s", DOMAIN)
    return True