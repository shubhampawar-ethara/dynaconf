from __future__ import annotations
import copy
import importlib
import inspect
import multiprocessing
import os
import re
import warnings
from collections import defaultdict
from contextlib import contextmanager
from contextlib import suppress
from dataclasses import dataclass
from dataclasses import field
from functools import cached_property
from functools import lru_cache
from functools import wraps
from pathlib import Path
from typing import Any
from typing import Callable
from typing import Optional
from typing import Union
from dynaconf import default_settings
from dynaconf.loaders import default_loader
from dynaconf.loaders import enable_external_loaders
from dynaconf.loaders import env_loader
from dynaconf.loaders import execute_instance_hooks
from dynaconf.loaders import execute_module_hooks
from dynaconf.loaders import py_loader
from dynaconf.loaders import settings_loader
from dynaconf.loaders import yaml_loader
from dynaconf.loaders.base import SourceMetadata
from dynaconf.nodes import DataDict
from dynaconf.nodes import DataList
from dynaconf.strategies.filtering import PrefixFilter
from dynaconf.utils import BANNER
from dynaconf.utils import ensure_a_list
from dynaconf.utils import ensure_upperfied_list
from dynaconf.utils import ListMergeOptions
from dynaconf.utils import missing
from dynaconf.utils import normalize_kwargs
from dynaconf.utils import object_merge
from dynaconf.utils import RENAMED_VARS
from dynaconf.utils import upperfy
from dynaconf.utils.files import find_file
from dynaconf.utils.files import glob
from dynaconf.utils.functional import empty
from dynaconf.utils.functional import LazyObject
from dynaconf.utils.parse_conf import apply_converter
from dynaconf.utils.parse_conf import boolean_fix
from dynaconf.utils.parse_conf import converters
from dynaconf.utils.parse_conf import Lazy
from dynaconf.utils.parse_conf import parse_conf_data
from dynaconf.utils.parse_conf import true_values
from dynaconf.validator import ValidationError
from dynaconf.validator import ValidatorList
cache: dict = {}
cache_enabled = True
id_counter = multiprocessing.Value('i', 0)

class LazySettings(LazyObject):
    """Loads settings lazily from multiple sources:

        settings = Dynaconf(
            settings_files=["settings.toml"],  # path/glob
            environments=True,                 # activate layered environments
            envvar_prefix="MYAPP",             # `export MYAPP_FOO=bar`
            env_switcher="MYAPP_MODE",         # `export MYAPP_MODE=production`
            load_dotenv=True,                  # read a .env file
        )

    More options available on https://www.dynaconf.com/configuration/
    """

    def __init__(self, wrapped=None, **kwargs):
        """
        handle initialization for the customization cases

        :param wrapped: a deepcopy of this object will be wrapped (issue #596)
        :param kwargs: values that overrides default_settings
        """
        self._wrapper_class = kwargs.pop('_wrapper_class', Settings)
        self._kwargs = normalize_kwargs(kwargs)
        super().__init__()
        if wrapped:
            if self._django_override:
                self._wrapped = copy.deepcopy(wrapped)
            else:
                self._wrapped = wrapped

    def __getattr__(self, name):
        """Setup wrapped Setting instance on first access."""
        if self._wrapped is empty:
            self._setup()
        return getattr(self._wrapped, name)

    def _setup(self):
        """Initial setup, run once."""
        pass

    def configure(self, settings_module=None, **kwargs):
        """
        Allows user to reconfigure settings object passing a new settings
        module or separated kwargs

        :param settings_module: defines the settings file
        :param kwargs:  override default settings
        """
        pass

    @property
    def configured(self):
        """If wrapped is configured"""
        pass

    def __call__(self, *args, **kwargs):
        """Allow direct call of settings('val')
        in place of settings.get('val')
        """
        return self.get(*args, **kwargs)

@dataclass
class DynaconfConfig:
    """Dynaconf specific configuration.

    For internal use only.
    """
    fresh_vars: list[str] = field(default_factory=list)
    validate_only: Optional[list[str]] = None
    validate_exclude: Optional[list[str]] = None
    validate_only_current_env: bool = False
    post_hooks: list[Callable] = field(default_factory=list)
    fresh: bool = False
    dynaboxify: bool = True
    filter_strategy: Optional[PrefixFilter] = None
    defaults: Optional[dict] = None
    loaded_envs: list[str] = field(default_factory=list)
    loaded_hooks: dict[str, dict] = field(default_factory=lambda: defaultdict(dict))
    loaded_by_loaders: dict[SourceMetadata, Any] = field(default_factory=dict)
    loaded_py_modules: list[str] = field(default_factory=list)
    loaded_files: list[str] = field(default_factory=list)
    loaders: list[str] = field(default_factory=list)
    deleted: set[str] = field(default_factory=set)
    env_cache: dict = field(default_factory=dict)
    not_installed_warnings: list[str] = field(default_factory=list)

    def __post_init__(self):
        """Process values."""
        if not isinstance(self.post_hooks, list):
            self.post_hooks = ensure_a_list(self.post_hooks)

    def override_with(self, data: dict):
        """Override keys and ignore unknows items."""
        pass

class DynaconfCore:
    """Developer-facing settings manager."""

    def __init__(self, id: str, **kwargs):
        if 'dynaconf_options' in kwargs:
            _warn_incompatible_typed_dynaconf_arg()
        obj = kwargs.get('box_settings') or Settings()
        config = DynaconfConfig()
        config.override_with(kwargs)
        default_store = DataDict(box_settings=obj) if config.dynaboxify else {}
        store = kwargs.pop('_store', default_store)
        validators = kwargs.pop('validators', None)
        self._id = id
        self.obj = obj
        self.config = config
        self.store = store
        self.validators = ValidatorList(obj, validators=validators)

    def get_cached(self, key):
        pass

    def set_cached(self, key, value):
        pass

    def clear_cache(self, key=None):
        pass

    @cached_property
    def id(self):
        pass

    def __deepcopy__(self, memo):
        """Custom deepcopy to ensure unique id generation for copied cores."""
        import copy
        new_instance = self.__class__.__new__(self.__class__)
        memo[id(self)] = new_instance
        for key, value in self.__dict__.items():
            if key != 'id':
                setattr(new_instance, key, copy.deepcopy(value, memo))
        return new_instance

def invalidates_cache(func):
    """Decorator that clears the cache before calling the decorated method."""
    pass

class Settings:
    """User-facing settings object."""
    dynaconf_banner = BANNER

    def __init__(self, settings_module=None, **kwargs):
        """Execute loaders and custom initialization

        :param settings_module: defines the settings file
        :param kwargs:  override default settings
        """
        core = DynaconfCore('main', box_settings=self, **kwargs)
        config = core.config
        config.defaults = kwargs
        self.__core__ = core
        self.SETTINGS_MODULE = None
        if settings_module:
            self.set('SETTINGS_FILE_FOR_DYNACONF', settings_module, loader_identifier='init_settings_module')
        kwargs.pop('validators', None)
        for key, value in kwargs.items():
            self.set(key, value, loader_identifier='init_kwargs', validate=False, dotted_lookup=True)
        skip_loaders = kwargs.get('dynaconf_skip_loaders', False)
        skip_validators = kwargs.get('dynaconf_skip_validators', False)
        if not skip_loaders:
            self.execute_loaders()
        if not skip_validators:
            core.validators.validate(only=config.validate_only, exclude=config.validate_exclude, only_current_env=config.validate_only_current_env)

    @property
    def environ(self):
        pass

    @property
    def filter_strategy(self):
        pass

    @property
    def validators(self):
        pass

    @property
    def store(self):
        """Gets internal storage"""
        pass

    def __getattr__(self, key):
        try:
            if key != '__core__':
                core = self.__core__
                return core.get_cached(key)
        except KeyError:
            pass
        if _is_key_internal(key):
            value = super().__getattribute__(key)
            return value
        if _should_use_strict_uppercase(key, self):
            value = core.store.__getattribute__(key)
        else:
            value = self.get(key, default=empty)
            if value is empty:
                raise AttributeError(key)
            core.set_cached(key, value)
        return value

    def __getitem__(self, key):
        """Allow getting variables as dict keys `settings['KEY']`"""
        try:
            if key != '__core__':
                core = self.__core__
                return core.get_cached(key)
        except KeyError:
            pass
        value = self.get(key, default=empty)
        if value is empty:
            raise KeyError(f'{key} does not exist')
        core.set_cached(key, value)
        return value

    @invalidates_cache
    def __setattr__(self, name, value):
        """Allow `settings.FOO = 'value'` while keeping internal attrs."""
        if name in RESERVED_ATTRS:
            super().__setattr__(name, value)
        else:
            self.set(name, value)

    def __setitem__(self, key, value):
        """Allow `settings['KEY'] = 'value'`"""
        self.__setattr__(key, value)

    @invalidates_cache
    def __delattr__(self, name):
        """stores reference in `_deleted` for proper error management"""
        self.__core__.config.deleted.add(name)
        if hasattr(self, name):
            super().__delattr__(name)

    @invalidates_cache
    def __delitem__(self, name):
        self.__core__.config.deleted.add(name)
        self.set(name, '@del')

    def __contains__(self, item):
        """Respond to `item in settings`"""
        nested_sep = getattr(self, 'NESTED_SEPARATOR_FOR_DYNACONF', None)
        if isinstance(item, str) and nested_sep and (nested_sep in item):
            item = item.replace(nested_sep, '.')
        if isinstance(item, str) and '.' in item:
            return self.get(item, default=missing) is not missing
        return item.upper() in self.store or item.lower() in self.store

    def __dir__(self):
        """Enable auto-complete for code editors"""
        return RESERVED_ATTRS + [k.lower() for k in self.keys()] + list(self.keys())

    def __iter__(self):
        """Redirects to store object"""
        yield from self.store

    def __call__(self, *args, **kwargs):
        """Allow direct call of `settings('val')`
        in place of `settings.get('val')`
        """
        return self.get(*args, **kwargs)

    def items(self):
        """Redirects to store object"""
        pass

    def keys(self):
        """Redirects to store object"""
        pass

    def values(self):
        """Redirects to store object"""
        pass

    @invalidates_cache
    def setdefault(self, item, default, apply_default_on_none=False, env: str='unknown'):
        """Returns value if exists or set it as the given default

        apply_default_on_none: if True, default is set when value is None
        env: used to create the source identifier
        """
        pass

    def as_dict(self, env=None, internal=False):
        """Returns a dictionary with set key and values.

        :param env: Str env name, default self.current_env `DEVELOPMENT`
        :param internal: bool - should include dynaconf internal vars?
        """
        pass
    to_dict = as_dict

    def _dotted_get(self, dotted_key, default=None, parent=None, cast=None, tomlfy_filter=None, **kwargs):
        """
        Perform dotted key lookups and keep track of where we are.
        :param key: The name of the setting value, will always be upper case
        :param default: In case of not found it will be returned
        :param parent: Is there a pre-loaded parent in a nested data?
        """
        pass

    def get(self, key, default=None, cast=None, fresh=False, dotted_lookup=empty, parent=None, sysenv_fallback=None) -> Any:
        """
        Get a value from settings store, this is the preferred way to access::

            >>> from dynaconf import settings
            >>> settings.get('KEY')

        :param key: The name of the setting value, will always be upper case
        :param default: In case of not found it will be returned
        :param cast: Should cast in to @int, @float, @bool or @json ?
        :param fresh: Should reload from loaders store before access?
        :param dotted_lookup: Should perform dotted-path lookup?
        :param parent: Is there a pre-loaded parent in a nested data?
        :param sysenv_fallback: Should fallback to system environ if not found?
        :return: The value if found, default or None
        """
        pass

    def exists(self, key, fresh=False):
        """Check if key exists

        :param key: the name of setting variable
        :param fresh: if key should be taken from source directly
        :return: Boolean
        """
        pass

    @invalidates_cache
    def get_fresh(self, key, default=None, cast=None):
        """This is a shortcut to `get(key, fresh=True)`. always reload from
        loaders store before getting the var.

        :param key: The name of the setting value, will always be upper case
        :param default: In case of not found it will be returned
        :param cast: Should cast in to @int, @float, @bool or @json ?
        :return: The value if found, default or None
        """
        pass

    @invalidates_cache
    def get_environ(self, key, default=None, cast=None):
        """Get value from environment variable using os.environ.get

        :param key: The name of the setting value, will always be upper case
        :param default: In case of not found it will be returned
        :param cast: Should cast in to @int, @float, @bool or @json ?
         or cast must be true to use cast inference
        :return: The value if found, default or None
        """
        pass

    def exists_in_environ(self, key):
        """Return True if env variable is exported"""
        pass

    def as_bool(self, key):
        """Partial method for get with bool cast"""
        pass

    def as_int(self, key):
        """Partial method for get with int cast"""
        pass

    def as_float(self, key):
        """Partial method for get with float cast"""
        pass

    def as_json(self, key):
        """Partial method for get with json cast"""
        pass

    @property
    def loaded_envs(self):
        """Get or create internal loaded envs list"""
        pass

    @loaded_envs.setter
    def loaded_envs(self, value):
        """Setter for env list"""
        pass
    loaded_namespaces = loaded_envs

    @property
    def loaded_by_loaders(self):
        """Gets the internal mapping of LOADER -> values"""
        pass

    @invalidates_cache
    def from_env(self, env='', keep=False, **kwargs):
        """Return a new isolated settings object pointing to specified env.

        Example of settings.toml::

            [development]
            message = 'This is in dev'
            [other]
            message = 'this is in other env'

        Program::

            >>> from dynaconf import settings
            >>> print(settings.MESSAGE)
            'This is in dev'
            >>> print(settings.from_env('other').MESSAGE)
            'This is in other env'
            # The existing settings object remains the same.
            >>> print(settings.MESSAGE)
            'This is in dev'

        Arguments:
            env {str} -- Env to load (development, production, custom)

        Keyword Arguments:
            keep {bool} -- Keep pre-existing values (default: {False})
            kwargs {dict} -- Passed directly to new instance.
        """
        pass

    @contextmanager
    @invalidates_cache
    def using_env(self, env, clean=True, silent=True, filename=None):
        """
        This context manager allows the contextual use of a different env
        Example of settings.toml::

            [development]
            message = 'This is in dev'
            [other]
            message = 'this is in other env'

        Program::

            >>> from dynaconf import settings
            >>> print settings.MESSAGE
            'This is in dev'
            >>> with settings.using_env('OTHER'):
            ...    print settings.MESSAGE
            'this is in other env'

        :param env: Upper case name of env without any _
        :param clean: If preloaded vars should be cleaned
        :param silent: Silence errors
        :param filename: Custom filename to load (optional)
        :return: context
        """
        pass
    using_namespace = using_env

    @contextmanager
    @invalidates_cache
    def fresh(self):
        """
        this context manager force the load of a key direct from the store::

            $ export DYNACONF_VALUE='Original'
            >>> from dynaconf import settings
            >>> print settings.VALUE
            'Original'
            $ export DYNACONF_VALUE='Changed Value'
            >>> print settings.VALUE  # will not be reloaded from env vars
            'Original
            >>> with settings.fresh(): # inside this context all is reloaded
            ...    print settings.VALUE
            'Changed Value'

        an alternative is using `settings.get_fresh(key)`

        :return: context
        """
        pass

    @property
    def current_env(self):
        """Return the current active env"""
        pass
    current_namespace = current_env

    @property
    def settings_module(self):
        """Gets SETTINGS_MODULE variable"""
        pass
    settings_file = settings_module

    @invalidates_cache
    def setenv(self, env=None, clean=True, silent=True, filename=None):
        """Used to interactively change the env
        Example of settings.toml::

            [development]
            message = 'This is in dev'
            [other]
            message = 'this is in other env'

        Program::

            >>> from dynaconf import settings
            >>> print settings.MESSAGE
            'This is in dev'
            >>> with settings.using_env('OTHER'):
            ...    print settings.MESSAGE
            'this is in other env'

        :param env: Upper case name of env without any _
        :param clean: If preloaded vars should be cleaned
        :param silent: Silence errors
        :param filename: Custom filename to load (optional)
        :return: context
        """
        pass
    namespace = setenv

    @invalidates_cache
    def clean(self, *args, **kwargs):
        """Clean all loaded values to reload when switching envs"""
        pass

    @invalidates_cache
    def unset(self, key, force=False):
        """Unset on all references

        :param key: The key to be unset
        :param force: Bypass default checks and force unset
        """
        pass

    @invalidates_cache
    def unset_all(self, keys, force=False):
        """Unset based on a list of keys

        :param keys: a list of keys
        :param force: Bypass default checks and force unset
        """
        pass

    def _dotted_set(self, dotted_key: str, value, tomlfy=False, validate=empty, tomlfy_filter=None, list_merge: ListMergeOptions='shallow', **kwargs):
        """Sets dotted keys as nested dictionaries.

        Dotted set will always reassign the value, to merge use `@merge` token

        Arguments:
            dotted_key: A traversal name. E.g: foo.bar.zaz
            value: The value to set to the nested value.

        Keyword Arguments:
            tomlfy: Perform toml parsing (default: {False})
            validate: Pass the flag to validate down
            list_merge: The strategy used for list merging
        """
        pass

    @invalidates_cache
    def set(self, key, value, loader_identifier: SourceMetadata | str | None=None, tomlfy=False, dotted_lookup=empty, is_secret='DeprecatedArgument', validate=empty, merge=empty, tomlfy_filter: tuple[str, ...] | None=None):
        """Set a value storing references for the loader

        :param key: The key to store. Can be of any type.
        :param value: The raw value to parse and store
        :param loader_identifier: Optional loader name e.g: toml, yaml etc.
                                  Or instance of SourceMetadata
        :param tomlfy: Bool define if value is parsed by toml (defaults False)
        :param merge: Bool define if existing nested data will be merged.
        :param validate: Bool define if validation will be triggered
        :param tomlfy_filter: Optional tuple with the keys where tomlfy should apply
        """
        pass

    @invalidates_cache
    def update(self, data=None, loader_identifier=None, tomlfy=False, merge=empty, is_secret='DeprecatedArgument', dotted_lookup=empty, validate=empty, tomlfy_filter=None, **kwargs):
        """
        Update values in the current settings object without saving in stores::

            >>> from dynaconf import settings
            >>> print settings.NAME
            'Bruno'
            >>> settings.update({'NAME': 'John'}, other_value=1)
            >>> print settings.NAME
            'John'
            >>> print settings.OTHER_VALUE
            1

        :param data: Data to be updated
        :param loader_identifier: Only to be used by custom loaders
        :param tomlfy: Bool define if value is parsed by toml (defaults False)
        :param merge: Bool define if existing nested data will be merged.
        :param validate: Bool define if validators will trigger automatically
        :param kwargs: extra values to update
        :return: None
        """
        pass

    def _merge_before_set(self, existing, value, identifier: SourceMetadata | None=None, context_merge=empty, list_merge='merge'):
        """
        Merge the new value being set with the existing value before set
        Returns the merged value and the updated identifier (for inspecting).
        """
        pass

    @property
    def loaders(self):
        """Return available loaders"""
        pass

    @invalidates_cache
    def reload(self, env=None, silent=None):
        """Clean end Execute all loaders"""
        pass

    def execute_loaders(self, env=None, silent=None, key=None, filename=None, loaders=None):
        """Execute all internal and registered loaders

        :param env: The environment to load
        :param silent: If loading errors is silenced
        :param key: if provided load a single key
        :param filename: optional custom filename to load
        :param loaders: optional list of loader modules
        """
        pass

    def pre_load(self, env, silent, key):
        """Do we have any file to pre-load before main settings file?"""
        pass

    def load_includes(self, env, silent, key):
        """Do we have any nested includes we need to process?"""
        pass

    @invalidates_cache
    def load_file(self, path=None, env=None, silent=True, key=None, validate=empty, run_hooks=True):
        """Programmatically load files from ``path``.

        When using relative paths, the basedir fallbacks in this order:
        - ROOT_PATH_FOR_DYNACONF
        - Directory of the last loaded file
        - CWD

        :param path: A single filename, a glob or a file list
        :param env: Which env to load from file (default current_env)
        :param silent: Should raise errors?
        :param key: Load a single key?
        :param validate: Should trigger validation?
        :param run_hooks: Should run collected hooks?
        """
        pass

    @property
    def _root_path(self):
        """ROOT_PATH_FOR_DYNACONF or the path of first loaded file or '.'"""
        pass

    def load_extra_yaml(self, env, silent, key):
        """This is deprecated, kept for compat

        .. deprecated:: 1.0.0
            Use multiple settings or INCLUDES_FOR_DYNACONF files instead.
        """
        pass

    def path_for(self, *args):
        """Path containing _root_path"""
        pass

    def find_file(self, *args, **kwargs):
        pass

    def flag(self, key, env=None):
        """Feature flagging system
        write flags to redis
        $ dynaconf write redis -s DASHBOARD=1 -e premiumuser
        meaning: Any premium user has DASHBOARD feature enabled

        In your program do::

            # premium user has access to dashboard?
            >>> if settings.flag('dashboard', 'premiumuser'):
            ...     activate_dashboard()

        The value is ensured to be loaded fresh from redis server

        It also works with file settings but the recommended is redis
        as the data can be loaded once it is updated.

        :param key: The flag name
        :param env: The env to look for
        """
        pass

    def populate_obj(self, obj, keys=None, ignore=None, merge=False, merge_unique=False, internal=False, convert_to_dict=False):
        """Given the `obj` populate it using self.store items.

        :param obj: An object to be populated, a class instance.
        :param keys: A list of keys to be included.
        :param ignore: A list of keys to be excluded.
        :param merge: Merge values with values existing in object.
        :param merge_unique: Merge without duplication.
        :param internal: Include internal keys.
        :param convert_to_dict: Convert the settings to a pure dict (no Box)
         before populating.
        """
        pass

    def dynaconf_clone(self):
        """Clone the current settings object."""
        pass

    @property
    def dynaconf(self):
        """A proxy to access internal methods and attributes

        Starting in 3.0.0 Dynaconf now allows first level lower case
        keys that are not reserved keyword, so this is a proxy to
        internal methods and attrs.
        """
        pass

    @property
    def logger(self):
        """backwards compatibility with pre 3.0 loaders
        In dynaconf 3.0.0 logger and debug messages has been removed.
        """
        pass

    def is_overridden(self, setting):
        """This is to provide Django DJDT support: issue 382"""
        pass
'Upper case default settings'
UPPER_DEFAULT_SETTINGS = [k for k in dir(default_settings) if k.isupper()]
'Attributes created on Settings before 3.0.0. Remove in 4.0.0'
RESERVED_ATTRS = ['__core__', '_kwargs', 'SETTINGS_MODULE', 'loaded_envs', 'from_env', '_registered_hooks', '_REGISTERED_HOOKS']
_INTERNAL_KEYS = set(RESERVED_ATTRS + UPPER_DEFAULT_SETTINGS)
_PUBLIC_PROPERTIES = [name for name, _ in inspect.getmembers(Settings, lambda x: isinstance(x, property))]

@lru_cache
def _is_key_internal(key: str | int) -> bool:
    pass

def _should_use_strict_uppercase(key, obj):
    pass

def _should_load_dotenv(kwargs):
    """Chicken and egg problem, we must manually check envvar
    before deciding if we are loading envvars :)"""
    pass

def _warn_global_settings_deprecation():
    pass

def _warn_incompatible_typed_dynaconf_arg():
    pass

def _get_with_default(data: dict | list, key: str, default):
    pass

def get_unique_id():
    pass