"""Inspecting module"""
from __future__ import annotations
import json
import sys
from contextlib import suppress
from functools import partial
from importlib.metadata import PackageNotFoundError
from importlib.metadata import version
from pathlib import PosixPath
from typing import Any
from typing import Callable
from typing import Literal
from typing import Protocol
from typing import TextIO
from typing import TYPE_CHECKING
from typing import Union
from dynaconf.loaders.base import SourceMetadata
from dynaconf.nodes import DataDict
from dynaconf.nodes import DataList
from dynaconf.utils.functional import empty
from dynaconf.utils.parse_conf import Lazy
from dynaconf.vendor.ruamel.yaml import YAML
if TYPE_CHECKING:
    from dynaconf.base import LazySettings
    from dynaconf.base import Settings
json_pretty = partial(json.dump, indent=2, default=str)
json_compact = partial(json.dump, default=str)

def yaml_dumper_with_defaults(data: dict, text_stream: TextIO) -> None:
    """Easier way to get YAML dumper to handle unseralizable types"""
    pass
builtin_dumpers = {'yaml': yaml_dumper_with_defaults, 'json': json_pretty, 'json-compact': json_compact}
DumperPreset = Union[Literal['yaml'], Literal['json'], Literal['json-compact']]

class DumperType(Protocol):

    def __call__(self, data: dict, text_stream: TextIO) -> None:
        ...

class ReportBuilderType(Protocol):

    def __call__(self, *, key: str | None, env: str | None, new_first: bool | None, include_internal: bool | None, history_limit: int | None, current: Any, history: list[dict] | None) -> dict:
        ...

class KeyNotFoundError(Exception):
    pass

class EnvNotFoundError(Exception):
    pass

class OutputFormatError(Exception):
    pass

def inspect_settings(settings: Settings | LazySettings, key: str | None=None, env: str | None=None, *, new_first: bool=True, history_limit: int | None=None, include_internal: bool=False, to_file: str | PosixPath | None=None, print_report: bool=False, dumper: DumperPreset | DumperType | None=None, report_builder: ReportBuilderType | None=None):
    """
    Print and return the loading history of a settings object.

    Optional arguments must be provided as kwargs.

    :param settings: A Dynaconf instance
    :param key: String dotted path. E.g "path.to.key"
    :param env: Filter by this env

    :param new_first: If True, uses newest to oldest loading order
    :param history_limit: Limits how many entries are shown
    :param include_internal: If True, include internal loaders (e.g. defaults).
        This has effect only if key is not provided.
    :param to_file: If specified, write to this filename
    :param print_report: If true, prints the dumped report to stdout
    :param dumper: Accepts preset strings (e.g. "yaml", "json") or custom
        dumper callable ``(dict, TextIO) -> None``. Defaults to "yaml"
    :param report_builder: if provided, it is used to generate the report

    :return: Dict with a dict containing report data
    :rtype: dict
    """
    pass

def _default_report_builder(**kwargs) -> dict:
    """
    Default inspect report builder.

    Accept the kwargs passed inside `inspect_settings` and returns a dict with
    {header, current, history} as top-level keys.
    """
    pass

def get_history(obj: Settings | LazySettings, key: str | None=None, *, filter_callable: Callable[[SourceMetadata], bool] | None=None, include_internal: bool=False, history_limit: int | None=None) -> list[dict]:
    """
    Gets data from `settings.loaded_by_loaders` in order of loading with
    optional filtering options.

    Returns a list of dict in new-first order, where the dict contains the
    data and it's source metadata.

    :param obj: Setting object which contain the data
    :param key: Key path to desired key. Use all if not provided
    :param filter_callable: Takes SourceMetadata and returns a boolean
    :param include_internal: If True, include internal loaders (e.g. defaults).
        This has effect only if key is not provided.
    history_limit: limits how many entries are shown

    Example:
        >>> settings = Dynaconf(...)
        >>> _get_history(settings)
        [
            {
                "loader": "yaml"
                "identifier": "path/to/file.yml"
                "env": "default"
                "data": {"foo": 123, "spam": "eggs"}
            },
            ...
        ]
    """
    pass

def _ensure_serializable(data: DataList | DataDict) -> dict | list:
    """
    Converts box dict or list types to regular python dict or list
    Bypasses other values.
    {
        "foo": [1,2,3, {"a": "A", "b": "B"}],
        "bar": {"a": "A", "b": [1,2,3]},
    }
    """
    pass

def _get_data_by_key(data: dict, key_dotted_path: str, default: Any=None, sep='__') -> Any:
    """
    Returns value found in data[key] using dot-path str (e.g, "path.to.key").
    Raises KeyError if not found
    """
    pass

def get_debug_info(settings: Settings | LazySettings, verbosity: int=0, key: str | None=None) -> dict:
    """Returns a dict with debug info about the settings object"""
    pass

def print_debug_info(settings: Settings | LazySettings, *, dumper: DumperPreset | DumperType | None=None, verbosity: int=0, key: str | None=None):
    """Calls dumper with settings debug info"""
    pass