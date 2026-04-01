"""The nodes model for dynaconf.

Internally, the user facing settings object are special data nodes that can store metadata about themselves.
These data nodes are DataDict and DataList, which replaces the Box-based objects of dynaconf<3.3.0.
In general, they behave like their dict and list counterparts, but they contain a single private
entrypoint for that special metadata at `<node>.__meta__`.

The metadata stores the node's internal state and the global app state, which is a shared object called
`DynaconfCore`. The internal/individual node state may be values like it's schema, associated hooks and
lazy values. This global state is responsible for managing internal configurations and functionality, like
the legacy `Settings` attributes `._fresh, ._store, ._deleted, etc`.
"""
from __future__ import annotations
import contextvars
import copy
import inspect
import warnings
from dataclasses import dataclass
from typing import Optional
from typing import TYPE_CHECKING
from typing import Union
import dynaconf.utils as ut
from dynaconf.utils.functional import empty
from dynaconf.vendor.box import converters
if TYPE_CHECKING:
    from dynaconf.base import DynaconfCore

class DynaconfNotInitialized(BaseException):
    ...

class AccessError(KeyError, AttributeError):
    ...

@dataclass
class NodeMetadata:
    """
    The namespace for any internal state of the data-node.
    """
    core: Optional[DynaconfCore] = None
    data_env: str = 'default'

class DataDict(dict):

    def __init__(self, *args, **kwargs):
        core = kwargs.pop('box_settings', kwargs.pop('core', None))
        super().__init__(*args, **kwargs)
        self.__meta__ = NodeMetadata(core=core)
        convert_containers(self, self.items(), core)

    def update(self, data):
        pass

    def setdefault(self, k, v):
        pass

    def copy(self, bypass_eval=False):
        pass

    def get(self, item, default=None, bypass_eval=False):
        pass

    def __copy__(self):
        return self.copy()

    def __getitem__(self, item):
        try:
            result = super().__getitem__(item)
        except (AttributeError, KeyError):
            n_item = ut.find_the_correct_casing(item, tuple(self.keys())) or item
            result = super().__getitem__(n_item)
        return recursively_evaluate_lazy_format(result, self.__meta__.core)

    def __getattr__(self, attr):
        try:
            return self.__getitem__(attr)
        except KeyError:
            raise AccessError(attr)

    def items(self, bypass_eval=False):
        pass

    def __setitem__(self, k, v):
        result = ensure_containers(v, self.__meta__.core)
        super().__setitem__(k, result)

    def __setattr__(self, k, v):
        if k == '__meta__':
            return super().__setattr__(k, v)
        self[k] = v

    def __delitem__(self, k):
        resolved = ut.find_the_correct_casing(k, tuple(self.keys())) or k
        super().__delitem__(resolved)

    def __delattr__(self, name):
        self.__delitem__(name)

    def __repr__(self):
        return f'{dict(self)}'

    def __iter__(self):
        yield from self.keys()

    def __contains__(self, key):
        resolved = ut.find_the_correct_casing(key, tuple(self.keys())) or key
        return super().__contains__(resolved)

    def __dir__(self):
        keys = list(self.keys())
        reserved = [item[0] for item in inspect.getmembers(DataDict) if not item[0].startswith('__')]
        result = keys + [k.lower() for k in keys] + [k.upper() for k in keys] + reserved
        return result

    def to_dict(self):
        """
        Turn the DataDict and sub DataDicts back into a native python dictionary.

        :return: python dictionary of this DataDict
        """
        pass

    def merge_update(self, __m=None, **kwargs):
        """Merge update with another dict"""
        pass

    def to_json(self, filename=None, encoding='utf-8', errors='strict', **json_kwargs):
        """
        Transform the DataDict object into a JSON string.

        :param filename: If provided will save to file
        :param encoding: File encoding
        :param errors: How to handle encoding errors
        :param json_kwargs: additional arguments to pass to json.dump(s)
        :return: string of JSON (if no filename provided)
        """
        pass

    def to_yaml(self, filename=None, default_flow_style=False, encoding='utf-8', errors='strict', **yaml_kwargs):
        """
        Transform the DataDict object into a YAML string.

        :param filename:  If provided will save to file
        :param default_flow_style: False will recursively dump dicts
        :param encoding: File encoding
        :param errors: How to handle encoding errors
        :param yaml_kwargs: additional arguments to pass to yaml.dump
        :return: string of YAML (if no filename provided)
        """
        pass

    def to_toml(self, filename=None, encoding='utf-8', errors='strict'):
        """
        Transform the DataDict object into a toml string.

        :param filename: File to write toml object too
        :param encoding: File encoding
        :param errors: How to handle encoding errors
        :return: string of TOML (if no filename provided)
        """
        pass

    @classmethod
    def from_json(cls, json_string=None, filename=None, encoding='utf-8', errors='strict', **kwargs):
        """
        Transform a json object string into a DataDict object. If the incoming
        json is a list, you must use DataList.from_json.

        :param json_string: string to pass to `json.loads`
        :param filename: filename to open and pass to `json.load`
        :param encoding: File encoding
        :param errors: How to handle encoding errors
        :param kwargs: parameters to pass to `DataDict()` or `json.loads`
        :return: DataDict object from json data
        """
        pass

    @classmethod
    def from_yaml(cls, yaml_string=None, filename=None, encoding='utf-8', errors='strict', **kwargs):
        """
        Transform a yaml object string into a DataDict object. By default will use SafeLoader.

        :param yaml_string: string to pass to `yaml.load`
        :param filename: filename to open and pass to `yaml.load`
        :param encoding: File encoding
        :param errors: How to handle encoding errors
        :param kwargs: parameters to pass to `DataDict()` or `yaml.load`
        :return: DataDict object from yaml data
        """
        pass

    @classmethod
    def from_toml(cls, toml_string=None, filename=None, encoding='utf-8', errors='strict', **kwargs):
        """
        Transforms a toml string or file into a DataDict object

        :param toml_string: string to pass to `toml.load`
        :param filename: filename to open and pass to `toml.load`
        :param encoding: File encoding
        :param errors: How to handle encoding errors
        :param kwargs: parameters to pass to `DataDict()`
        :return: DataDict object from toml data
        """
        pass

class DataList(list):

    def __init__(self, *args, **kwargs):
        core = kwargs.pop('box_settings', kwargs.pop('core', None))
        super().__init__(*args, **kwargs)
        self.__meta__ = NodeMetadata(core=core)
        convert_containers(self, enumerate(self), core)

    def copy(self):
        pass

    def append(self, v):
        pass

    def insert(self, i, v):
        pass

    def extend(self, data):
        pass

    def __getitem__(self, index):
        result = super().__getitem__(index)
        return recursively_evaluate_lazy_format(result, self.__meta__.core)

    def __setitem__(self, k, v):
        super().__setitem__(k, ensure_containers(v, self.__meta__.core))

    def __add__(self, v):
        super().__add__(ensure_containers(v, self.__meta__.core))

    def __iadd__(self, v):
        return super().__iadd__(ensure_containers(v, self.__meta__.core))

    def __repr__(self):
        return f'{list(self)!r}'

    def __copy__(self):
        box_deprecation_warning('__copy__', 'DataList')
        return self.copy()

    def __deepcopy__(self, memo=None):
        box_deprecation_warning('__deepcopy__', 'DataList')
        out = self.__class__(core=self.__meta__.core)
        memo = memo or {}
        memo[id(self)] = out
        for k in self:
            out.append(copy.deepcopy(k, memo=memo))
        return out

    def to_list(self):
        """
        Turn the DataList and sub DataLists back into a native python list.

        :return: python list of this DataList
        """
        pass

    def to_json(self, filename=None, encoding='utf-8', errors='strict', multiline=False, **json_kwargs):
        """
        Transform the DataList object into a JSON string.

        :param filename: If provided will save to file
        :param encoding: File encoding
        :param errors: How to handle encoding errors
        :param multiline: Put each item in list onto it's own line
        :param json_kwargs: additional arguments to pass to json.dump(s)
        :return: string of JSON or return of `json.dump`
        """
        pass

    def to_yaml(self, filename=None, default_flow_style=False, encoding='utf-8', errors='strict', **yaml_kwargs):
        """
        Transform the DataList object into a YAML string.

        :param filename:  If provided will save to file
        :param default_flow_style: False will recursively dump dicts
        :param encoding: File encoding
        :param errors: How to handle encoding errors
        :param yaml_kwargs: additional arguments to pass to yaml.dump
        :return: string of YAML or return of `yaml.dump`
        """
        pass

    def to_toml(self, filename=None, key_name='toml', encoding='utf-8', errors='strict'):
        """
        Transform the DataList object into a toml string.

        :param filename: File to write toml object too
        :param key_name: Specify the name of the key to store the string under
            (cannot directly convert to toml)
        :param encoding: File encoding
        :param errors: How to handle encoding errors
        :return: string of TOML (if no filename provided)
        """
        pass

    def to_csv(self, filename, encoding='utf-8', errors='strict'):
        """
        Transform the DataList object into a CSV file.

        :param filename: File to write CSV data to
        :param encoding: File encoding
        :param errors: How to handle encoding errors
        """
        pass

    @classmethod
    def from_json(cls, json_string=None, filename=None, encoding='utf-8', errors='strict', multiline=False, **kwargs):
        """
        Transform a json object string into a DataList object. If the incoming
        json is a dict, you must use DataDict.from_json.

        :param json_string: string to pass to `json.loads`
        :param filename: filename to open and pass to `json.load`
        :param encoding: File encoding
        :param errors: How to handle encoding errors
        :param multiline: One object per line
        :param kwargs: parameters to pass to `DataList()` or `json.loads`
        :return: DataList object from json data
        """
        pass

    @classmethod
    def from_yaml(cls, yaml_string=None, filename=None, encoding='utf-8', errors='strict', **kwargs):
        """
        Transform a yaml object string into a DataList object.

        :param yaml_string: string to pass to `yaml.load`
        :param filename: filename to open and pass to `yaml.load`
        :param encoding: File encoding
        :param errors: How to handle encoding errors
        :param kwargs: parameters to pass to `DataList()` or `yaml.load`
        :return: DataList object from yaml data
        """
        pass

    @classmethod
    def from_toml(cls, toml_string=None, filename=None, key_name='toml', encoding='utf-8', errors='strict', **kwargs):
        """
        Transforms a toml string or file into a DataList object

        :param toml_string: string to pass to `toml.load`
        :param filename: filename to open and pass to `toml.load`
        :param key_name: Specify the name of the key to pull the list from
            (cannot directly convert from toml)
        :param encoding: File encoding
        :param errors: How to handle encoding errors
        :param kwargs: parameters to pass to `DataList()`
        :return: DataList object from toml data
        """
        pass

    @classmethod
    def from_csv(cls, filename, encoding='utf-8', errors='strict'):
        """
        Transform a CSV file into a DataList object.

        :param filename: CSV file to read from
        :param encoding: File encoding
        :param errors: How to handle encoding errors
        :return: DataList object from CSV data
        """
        pass
DataNode = Union[DataDict, DataList]

def init_core(node, dynaconf_core: DynaconfCore):
    pass

def get_core(node, raises=True) -> DynaconfCore:
    pass

def convert_containers(data: dict | list | DataNode, iter, core):
    pass
_eval_stack_ctx = contextvars.ContextVar('_eval_stack_ctx', default=None)

def recursively_evaluate_lazy_format(value, settings):
    """Given a value as a data structure, traverse all its members
    to find Lazy values and evaluate it.

    For example: Evaluate values inside lists and dicts

    Includes circular reference detection to prevent infinite loops.

    Uses contextvars for context-local storage, ensuring proper isolation
    in both threaded and async (asyncio) environments.
    """
    pass

def ensure_containers(data, core):
    pass

def box_deprecation_warning(method_name: str, class_name: str, alternative: Optional[str]=None):
    """Issue a deprecation warning for Box compatibility methods."""
    pass