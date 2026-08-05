from homeassistant.core import HomeAssistant

DOMAIN = "ha_jellyfin_airdate_calendar"


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    return True