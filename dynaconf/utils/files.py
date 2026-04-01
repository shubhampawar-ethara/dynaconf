from __future__ import annotations
import inspect
import os
import re
import sys
from glob import glob as python_glob
from dynaconf.utils import deduplicate

def _walk_to_root(path, break_at=None):
    """
    Directories starting from the given directory up to the root or break_at
    """
    pass
SEARCHTREE = []

def find_file(filename='.env', project_root=None, skip_files=None, **kwargs):
    """Search in increasingly higher folders for the given file
    Returns path to the file if found, or an empty string otherwise.

    This function will build a `search_tree` based on:

    - Project_root if specified
    - Invoked script location and its parents until root
    - Current working directory

    For each path in the `search_tree` it will also look for an
    additional `./config` folder.
    """
    pass

def read_file(path, **kwargs):
    pass

def get_local_filename(filename):
    """Takes a filename like `settings.toml` and returns `settings.local.toml`

    Arguments:
        filename {str} -- The filename or complete path

    Returns:
        [str] -- The same name or path with `.local.` added.
    """
    pass
magic_check = re.compile('([*?[])')
magic_check_bytes = re.compile(b'([*?[])')

def has_magic(s):
    """Taken from python glob module"""
    pass

def glob(pathname, *, root_dir=None, dir_fd=None, recursive=True, include_hidden=True):
    """Redefined std glob assuming some defaults.
    and fallback for diffente python versions."""
    pass