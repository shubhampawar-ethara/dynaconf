from __future__ import annotations
from dynaconf.loaders.base import SourceMetadata
from dynaconf.utils import build_env_list
from dynaconf.utils import upperfy
from dynaconf.utils.parse_conf import parse_conf_data
from dynaconf.utils.parse_conf import unparse_conf_data
try:
    from redis import StrictRedis
except ImportError:
    StrictRedis = None
IDENTIFIER = 'redis'

def _get_redis_client(obj):
    """Create a Redis client from settings.

    If REDIS_URL_FOR_DYNACONF is set, uses StrictRedis.from_url() which
    supports all URL schemes including rediss:// for TLS connections.
    Otherwise falls back to creating a client from REDIS_FOR_DYNACONF kwargs.

    :param obj: the settings instance
    :return: StrictRedis client
    """
    pass

def load(obj, env=None, silent=True, key=None, validate=False):
    """Reads and loads in to "settings" a single key or all keys from redis

    :param obj: the settings instance
    :param env: settings env default='DYNACONF'
    :param silent: if errors should raise
    :param key: if defined load a single key, else load all in env
    :return: None
    """
    pass

def write(obj, data=None, **kwargs):
    """Write a value in to loader source

    :param obj: settings object
    :param data: vars to be stored
    :param kwargs: vars to be stored
    :return:
    """
    pass

def delete(obj, key=None):
    """
    Delete a single key if specified, or all env if key is none
    :param obj: settings object
    :param key: key to delete from store location
    :return: None
    """
    pass