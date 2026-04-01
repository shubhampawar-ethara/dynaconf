from __future__ import annotations
from contextlib import suppress
from os import environ
from dynaconf.loaders.base import SourceMetadata
from dynaconf.utils import missing
from dynaconf.utils import upperfy
from dynaconf.utils.parse_conf import boolean_fix
from dynaconf.utils.parse_conf import parse_conf_data
DOTENV_IMPORTED = False
with suppress(ImportError, FileNotFoundError):
    from dynaconf.vendor.dotenv import cli as dotenv_cli
    DOTENV_IMPORTED = True
IDENTIFIER_PREFIX = 'env'

def load(obj, env=None, silent=True, key=None, validate=False, identifier='global'):
    """Loads envvars with prefixes:

    `DYNACONF_` (default global) or `$(ENVVAR_PREFIX_FOR_DYNACONF)_`

    if envvar_prefix is set to:
      str: -> load {str}_*
      str,str1 -> load [{str}_, {str1}_]
      False -> load *
      None -> return not loading anything
    """
    pass

def load_from_env(obj, prefix=False, key=None, silent=False, identifier=IDENTIFIER_PREFIX, env=False, validate=False):
    pass

def write(settings_path, settings_data, **kwargs):
    """Write data to .env file"""
    pass