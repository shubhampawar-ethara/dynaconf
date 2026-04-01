from __future__ import annotations
import json
import os
import warnings
from collections import defaultdict
from collections.abc import Iterator
from collections.abc import Sequence
from functools import lru_cache
from pathlib import Path
from typing import Any
from typing import Literal
from typing import Optional
from typing import TYPE_CHECKING
from typing import TypedDict
from typing import TypeVar
from dynaconf.utils.functional import empty
if TYPE_CHECKING:
    from dynaconf.base import LazySettings
    from dynaconf.base import Settings
    from dynaconf.nodes import DataDict
    from dynaconf.nodes import DataNode
BANNER = '\n██████╗ ██╗   ██╗███╗   ██╗ █████╗  ██████╗ ██████╗ ███╗   ██╗███████╗\n██╔══██╗╚██╗ ██╔╝████╗  ██║██╔══██╗██╔════╝██╔═══██╗████╗  ██║██╔════╝\n██║  ██║ ╚████╔╝ ██╔██╗ ██║███████║██║     ██║   ██║██╔██╗ ██║█████╗\n██║  ██║  ╚██╔╝  ██║╚██╗██║██╔══██║██║     ██║   ██║██║╚██╗██║██╔══╝\n██████╔╝   ██║   ██║ ╚████║██║  ██║╚██████╗╚██████╔╝██║ ╚████║██║\n╚═════╝    ╚═╝   ╚═╝  ╚═══╝╚═╝  ╚═╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝╚═╝\n'
if os.name == 'nt':
    BANNER = 'DYNACONF'
ListMergeOptions = Literal['merge', 'shallow', 'deep']

def object_merge(old: Any, new: Any, unique: bool=False, full_path: Optional[list[str]]=None, list_merge: ListMergeOptions='merge') -> Any:
    """
    Recursively merge two data structures, new is mutated in-place.

    :param old: The existing data.
    :param new: The new data to get old values merged in to.
    :param unique: When set to True existing list items are not set.
    :param full_path: Indicates the elements of a tree.
    :param list_merge: Methods to use to merge lists
        - merge: default merge behavior, i.e. (unique) concatenation
        - shallow: replace the top-most level list of the nested structure
        - deep: iteratively traverse the nested structure and replace
            the element in the list at the level specified by the full_path
    """
    pass

def recursive_get(obj: DataDict | dict[str, int] | dict[str, str | int], names: list[str] | None) -> Any:
    """Given a dot accessible object and a list of names `foo.bar.[1].zaz`
    gets recursively all names one by one obj.foo.bar.[1].zaz.
    """
    pass

def handle_metavalues(old: DataDict | dict[str, int] | dict[str, str | int], new: Any, list_merge: ListMergeOptions='merge') -> None:
    """
    Cleanup of MetaValues on new dict
    :param old: old values
    :param new: new values
    :param list_merge: Methods to use to merge lists
        - merge: default merge behavior, i.e. (unique) concatenation
        - shallow: replace the top-most level list of the nested structure
        - deep: iteratively traverse the nested structure and replace
            the element in the list at the level specified by the full_path
    """
    pass

class FakeCore:
    """
    Workaround to support DynaconfCore + DynaconfConfig in DynaconfDict.

    When/if re-writing the loaders module we should get rid of this.
    """

    def __init__(self, dynaconf_dict):
        self.dynaconf_dict = dynaconf_dict

    def __getattr__(self, name):
        if name == 'config':
            return self
        try:
            return getattr(self.dynaconf_dict, f'_{name}')
        except AttributeError:
            return getattr(self.dynaconf_dict, name)

    def __setattr__(self, name, value):
        underscore_name = f'_{name}'
        if name == 'dynaconf_dict':
            super().__setattr__(name, value)
        elif name in self.dynaconf_dict:
            setattr(self.dynaconf_dict, name, value)
        elif underscore_name in self.dynaconf_dict:
            setattr(self.dynaconf_dict, underscore_name, value)
        else:
            setattr(self.dynaconf_dict, name, value)

class DynaconfDict(dict):
    """A dict representing en empty Dynaconf object
    useful to run loaders in to a dict for testing"""

    def __init__(self, *args, **kwargs):
        self.__core__ = FakeCore(self)
        self._loaded_envs = []
        self._loaded_hooks = defaultdict(dict)
        self._loaded_py_modules = []
        self._loaded_files = []
        self._deleted = set()
        self._store = {}
        self._env_cache = {}
        self._loaded_by_loaders = {}
        self._loaders = []
        self._defaults = {}
        self.environ = os.environ
        self.SETTINGS_MODULE = None
        self.filter_strategy = kwargs.get('filter_strategy', None)
        self._not_installed_warnings = []
        self._validate_only = kwargs.pop('validate_only', None)
        self._validate_exclude = kwargs.pop('validate_exclude', None)
        super().__init__(*args, **kwargs)

    def set(self, key: str, value: str, *args, **kwargs) -> None:
        pass

    @staticmethod
    def get_environ(key, default=None):
        pass

    def exists(self, key: str, **kwargs) -> bool:
        pass
RENAMED_VARS = {'DYNACONF_NAMESPACE': 'ENV_FOR_DYNACONF', 'NAMESPACE_FOR_DYNACONF': 'ENV_FOR_DYNACONF', 'DYNACONF_SETTINGS_MODULE': 'SETTINGS_FILE_FOR_DYNACONF', 'DYNACONF_SETTINGS': 'SETTINGS_FILE_FOR_DYNACONF', 'SETTINGS_MODULE': 'SETTINGS_FILE_FOR_DYNACONF', 'SETTINGS_MODULE_FOR_DYNACONF': 'SETTINGS_FILE_FOR_DYNACONF', 'PROJECT_ROOT': 'ROOT_PATH_FOR_DYNACONF', 'PROJECT_ROOT_FOR_DYNACONF': 'ROOT_PATH_FOR_DYNACONF', 'DYNACONF_SILENT_ERRORS': 'SILENT_ERRORS_FOR_DYNACONF', 'DYNACONF_ALWAYS_FRESH_VARS': 'FRESH_VARS_FOR_DYNACONF', 'BASE_NAMESPACE_FOR_DYNACONF': 'DEFAULT_ENV_FOR_DYNACONF', 'GLOBAL_ENV_FOR_DYNACONF': 'ENVVAR_PREFIX_FOR_DYNACONF'}
MISSPELL_OPTIONS = {'settings_files': 'settings_file', 'SETTINGS_FILES': 'SETTINGS_FILE', 'environment': 'environments', 'ENVIRONMENT': 'ENVIRONMENTS'}

def normalize_kwargs(kwargs: dict[str, Any]) -> dict[str, Any]:
    """Resolve names in the user provided keyword arguments."""
    pass

class Missing:
    """
    Sentinel value object/singleton used to differentiate between ambiguous
    situations where `None` is a valid value.
    """

    def __bool__(self) -> bool:
        """Respond to boolean duck-typing."""
        return False

    def __eq__(self, other: DataDict | Missing) -> bool:
        """Equality check for a singleton."""
        return isinstance(other, self.__class__)
    __nonzero__ = __bool__

    def __repr__(self) -> str:
        """
        Unambiguously identify this string-based representation of Missing,
        used as a singleton.
        """
        return '<dynaconf.missing>'
missing = Missing()

def deduplicate(list_object: list[str]) -> list[str]:
    """Rebuild `list_object` removing duplicated and keeping order"""
    pass

def warn_deprecations(data: Any) -> None:
    pass

def trimmed_split(s: str, seps: str | tuple[str, str]=(';', ',')) -> list[str]:
    """Given a string s, split is by one of the seps."""
    pass
T = TypeVar('T')

def ensure_a_list(data: T | list[T]) -> list[T]:
    """Ensure data is a list or wrap it in a list"""
    pass

def ensure_upperfied_list(sequence: Sequence) -> list:
    """Ensure list of strings contains upperfied items."""
    pass

def build_env_list(obj: Settings | LazySettings, env: str | None) -> list[str]:
    """Build env list for loaders to iterate.

    Arguments:
        obj {LazySettings} -- A Dynaconf settings instance
        env {str} -- The current env to be loaded

    Returns:
        [str] -- A list of string names of the envs to load.
    """
    pass

@lru_cache
def upperfy(key: str) -> str:
    """Receive a string key and returns its upper version.

    Example:

      input: foo
      output: FOO

      input: foo_bar
      output: FOO_BAR

      input: foo__bar__ZAZ
      output: FOO__bar__ZAZ

    Arguments:
        key {str} -- A string key that may contain dunders `__`

    Returns:
        The key as upper case but keeping the nested elements.
    """
    pass

def multi_replace(text: str, patterns: dict[str, str]) -> str:
    """Replaces multiple pairs in a string

    Arguments:
        text {str} -- A "string text"
        patterns {dict} -- A dict of {"old text": "new text"}

    Returns:
        text -- str
    """
    pass

def extract_json_objects(text: str, decoder=json.JSONDecoder()) -> Iterator[dict[str, int | dict[Any, Any]]]:
    """Find JSON objects in text, and yield the decoded JSON data

    Does not attempt to look for JSON arrays, text, or other JSON types outside
    of a parent JSON object.

    """
    pass

def isnamedtupleinstance(value):
    """Check if value is a namedtuple instance

    stackoverflow.com/questions/2166818/
    how-to-check-if-an-object-is-an-instance-of-a-namedtuple
    """
    pass

@lru_cache
def find_the_correct_casing(key: str, data_keys: tuple[Any, ...]) -> str | None:
    """Given a key, find the proper casing in data.

    Return 'None' for non-str key types.

    Arguments:
        key {str} -- A key to be searched in data
        data {dict} -- A dict to be searched

    Returns:
        str -- The proper casing of the key in data
    """
    pass

def prepare_json(data: Any) -> Any:
    """Takes a data dict and transforms unserializable values to str for JSON.
    {1: PosixPath("/foo")} -> {"1": "/foo"}
    """
    pass

def container_items(container: dict | list):
    pass

def data_print(data: DataNode, debug=False):
    """Data print utilities.

    Params:
        data: The data to be displayed.
        debug: Whether internal info should be displayed for debugging
    """
    pass