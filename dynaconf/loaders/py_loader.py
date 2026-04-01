from __future__ import annotations
import errno
import importlib
import inspect
import types
from contextlib import suppress
from pathlib import Path
from dynaconf import default_settings
from dynaconf.loaders.base import SourceMetadata
from dynaconf.utils import DynaconfDict
from dynaconf.utils import object_merge
from dynaconf.utils import upperfy
from dynaconf.utils.files import find_file
from dynaconf.utils.functional import empty

def load(obj, settings_module, identifier='py', silent=False, key=None, validate=False):
    """
    Tries to import a python module

    Notes:
        It doesn't handle environment namespaces explicitly. Eg
            [default], [development], etc
        See tests/test_nested_loading.py sample python file
    """
    pass

def load_from_python_object(obj, mod, settings_module, key=None, identifier=None, validate=False):
    pass

def try_to_load_from_py_module_name(obj, name, key=None, identifier='py', silent=False, validate=False):
    """Try to load module by its string name.

    Arguments:
        obj {LAzySettings} -- Dynaconf settings instance
        name {str} -- Name of the module e.g: foo.bar.zaz

    Keyword Arguments:
        key {str} -- Single key to be loaded (default: {None})
        identifier {str} -- Name of identifier to store (default: 'py')
        silent {bool} -- Weather to raise or silence exceptions.
    """
    pass

def get_module(obj, filename, silent=False):
    pass

def import_from_filename(obj, filename, silent=False):
    """If settings_module is a filename path import it."""
    pass

def write(settings_path, settings_data, merge=True):
    """Write data to a settings file.

    :param settings_path: the filepath
    :param settings_data: a dictionary with data
    :param merge: boolean if existing file should be merged with new data
    """
    pass