from __future__ import absolute_import, print_function, unicode_literals
import io
import logging
import os
import re
import shutil
import sys
import tempfile
from collections import OrderedDict
from contextlib import contextmanager
from .compat import IS_TYPE_CHECKING, PY2, StringIO, to_env
from .parser import Binding, parse_stream
logger = logging.getLogger(__name__)
if IS_TYPE_CHECKING:
    from typing import Dict, Iterator, Match, Optional, Pattern, Union, Text, IO, Tuple
    if sys.version_info >= (3, 6):
        _PathLike = os.PathLike
    else:
        _PathLike = Text
    if sys.version_info >= (3, 0):
        _StringIO = StringIO
    else:
        _StringIO = StringIO[Text]
__posix_variable = re.compile('\n    \\$\\{\n        (?P<name>[^\\}:]*)\n        (?::-\n            (?P<default>[^\\}]*)\n        )?\n    \\}\n    ', re.VERBOSE)

def with_warn_for_invalid_lines(mappings):
    pass

class DotEnv:

    def __init__(self, dotenv_path, verbose=False, encoding=None, interpolate=True):
        self.dotenv_path = dotenv_path
        self._dict = None
        self.verbose = verbose
        self.encoding = encoding
        self.interpolate = interpolate

    @contextmanager
    def _get_stream(self):
        pass

    def dict(self):
        """Return dotenv as dict"""
        pass

    def parse(self):
        pass

    def set_as_environment_variables(self, override=False):
        """
        Load the current dotenv as system environemt variable.
        """
        pass

    def get(self, key):
        """
        """
        pass

def get_key(dotenv_path, key_to_get):
    """
    Gets the value of a given key from the given .env

    If the .env path given doesn't exist, fails
    """
    pass

@contextmanager
def rewrite(path):
    pass

def set_key(dotenv_path, key_to_set, value_to_set, quote_mode='always'):
    """
    Adds or Updates a key/value to the given .env

    If the .env path given doesn't exist, fails instead of risking creating
    an orphan .env somewhere in the filesystem
    """
    pass

def unset_key(dotenv_path, key_to_unset, quote_mode='always'):
    """
    Removes a given key from the given .env

    If the .env path given doesn't exist, fails
    If the given key doesn't exist in the .env, fails
    """
    pass

def resolve_nested_variables(values):
    pass

def _walk_to_root(path):
    """
    Yield directories starting from the given directory up to the root
    """
    pass

def find_dotenv(filename='.env', raise_error_if_not_found=False, usecwd=False):
    """
    Search in increasingly higher folders for the given file

    Returns path to the file if found, or an empty string otherwise
    """
    pass

def load_dotenv(dotenv_path=None, stream=None, verbose=False, override=False, interpolate=True, **kwargs):
    """Parse a .env file and then load all the variables found as environment variables.

    - *dotenv_path*: absolute or relative path to .env file.
    - *stream*: `StringIO` object with .env content.
    - *verbose*: whether to output the warnings related to missing .env file etc. Defaults to `False`.
    - *override*: where to override the system environment variables with the variables in `.env` file.
                  Defaults to `False`.
    """
    pass

def dotenv_values(dotenv_path=None, stream=None, verbose=False, interpolate=True, **kwargs):
    pass