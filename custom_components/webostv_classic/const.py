"""Constants for the LG webOS TV Classic integration."""

import asyncio

import aiohttp
from aiowebostv import WebOsTvCommandError

from homeassistant.const import Platform

# aiowebostv 2.0+ wraps connection failures in a separate exception.
try:
    from aiowebostv import WebOsTvConnectionError
except ImportError:
    _CONNECTION_EXCEPTIONS = ()
else:
    _CONNECTION_EXCEPTIONS = (WebOsTvConnectionError,)

DOMAIN = "webostv_classic"
PLATFORMS = [Platform.MEDIA_PLAYER]
DATA_HASS_CONFIG = "hass_config"
DEFAULT_NAME = "LG webOS TV"

ATTR_BUTTON = "button"
ATTR_PAYLOAD = "payload"
ATTR_SOUND_OUTPUT = "sound_output"

CONF_ON_ACTION = "turn_on_action"
CONF_SOURCES = "sources"

SERVICE_BUTTON = "button"
SERVICE_COMMAND = "command"
SERVICE_SELECT_SOUND_OUTPUT = "select_sound_output"

LIVE_TV_APP_ID = "com.webos.app.livetv"

WEBOSTV_EXCEPTIONS = (
    ConnectionResetError,
    WebOsTvCommandError,
    aiohttp.ClientConnectorError,
    aiohttp.ServerDisconnectedError,
    aiohttp.WSMessageTypeError,
    asyncio.TimeoutError,
    *_CONNECTION_EXCEPTIONS,
)
