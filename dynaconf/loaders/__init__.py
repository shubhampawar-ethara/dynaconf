from __future__ import annotations
import importlib
import os
from contextlib import suppress
from typing import Callable
from typing import TYPE_CHECKING
from dynaconf import constants as ct
from dynaconf import default_settings
from dynaconf.loaders import ini_loader
from dynaconf.loaders import json_loader
from dynaconf.loaders import py_loader
from dynaconf.loaders import toml_loader
from dynaconf.loaders import yaml_loader
from dynaconf.loaders.base import SourceMetadata
from dynaconf.nodes import DataDict
from dynaconf.utils import deduplicate
from dynaconf.utils import ensure_a_list
from dynaconf.utils.files import get_local_filename
from dynaconf.utils.files import glob
from dynaconf.utils.files import has_magic
from dynaconf.utils.parse_conf import false_values
if TYPE_CHECKING:
    from dynaconf.base import Settings

def default_loader(obj, defaults=None):
    """Initial loader for the initialization process.

    Steps:
    - Load default settings (from static module) + kwargs overrides (together)
    - Load envvar overrides
    """
    pass

def execute_instance_hooks(obj: Settings, hook_type: str, hook_functions: list[Callable]):
    """Execute hooks provided by Setting instance"""
    pass

def execute_module_hooks(hook, obj, env=None, silent=True, key=None, modules=None, files=None):
    """Execute dynaconf_hooks from module or filepath."""
    pass
execute_hooks = execute_module_hooks

def _get_unique_hook_id(hook_func, hook_source):
    """get unique identifier for a hook function.
    in most of cases this will be the function name@source_file
    however, if the function is a lambda, it will be a hash of the code object.
    because lambda functions are not hashable itself and we can't rely on its id.
    """
    pass

def _run_hook_module(hook_type, hook_module, obj, key=''):
    """
    Run a hook function from hook_module.

    Given a @hook_type, a @hook_module and a settings @obj, load the function
    and execute it if found.
    """
    pass

def _run_hook_function(obj: Settings, hook_type: str, hook_func: Callable, hook_source: str='default', key: str=''):
    """
    Run a hook function:

    It execute @hook_func, update the results into settings @obj and
    add it to _loaded_hook registry ([@hook_source][@hook_type])
    """
    pass

def settings_loader(obj, settings_module=None, env=None, silent=True, key=None, filename=None, validate=False, identifier='settings_loader'):
    """Loads from defined settings module

    :param obj: A dynaconf instance
    :param settings_module: A path or a list of paths e.g settings.toml
    :param env: Env to look for data defaults: development
    :param silent: Boolean to raise loading errors
    :param key: Load a single key if provided
    :param filename: optional filename to override the settings_module
    :param validate: Validate the loaded data
    :param identifier: Loader identifier
    """
    pass

def load_from_env_named_file(obj, env, key, validate, identifier, mod_file):
    """Load from env named file e.g: development_settings.py"""
    pass

def enable_external_loaders(obj):
    """Enable external service loaders like `VAULT_` and `REDIS_`
    looks forenv variables like `REDIS_ENABLED_FOR_DYNACONF`
    """
    pass

def write(filename, data, env=None, merge=False):
    """Writes `data` to `filename` infers format by file extension."""
    pass