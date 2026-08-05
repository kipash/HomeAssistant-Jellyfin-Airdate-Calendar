import logging

from homeassistant.core import HomeAssistant

DOMAIN = "ha-jellyfin-airdate-calendar"
_LOGGER = logging.getLogger(__name__)


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    _LOGGER.error("Setting up %s", DOMAIN)
    return True