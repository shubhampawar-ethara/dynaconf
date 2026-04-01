from __future__ import annotations
import importlib
import inspect as python_inspect
import json
import os
import pprint
import sys
import warnings
import webbrowser
from contextlib import redirect_stdout
from contextlib import suppress
from pathlib import Path
from typing import TYPE_CHECKING
from dynaconf import constants
from dynaconf import default_settings
from dynaconf import LazySettings
from dynaconf import loaders
from dynaconf import settings as legacy_settings
from dynaconf.base import Settings
from dynaconf.loaders.py_loader import get_module
from dynaconf.utils import prepare_json
from dynaconf.utils import upperfy
from dynaconf.utils.files import read_file
from dynaconf.utils.functional import empty
from dynaconf.utils.inspect import builtin_dumpers
from dynaconf.utils.inspect import EnvNotFoundError
from dynaconf.utils.inspect import inspect_settings
from dynaconf.utils.inspect import KeyNotFoundError
from dynaconf.utils.inspect import OutputFormatError
from dynaconf.utils.inspect import print_debug_info
from dynaconf.utils.parse_conf import parse_conf_data
from dynaconf.utils.parse_conf import unparse_conf_data
from dynaconf.validator import ValidationError
from dynaconf.validator import Validator
from dynaconf.vendor import click
from dynaconf.vendor import toml
from dynaconf.vendor import tomllib
if TYPE_CHECKING:
    from dynaconf.base import Settings
os.environ['PYTHONIOENCODING'] = 'utf-8'
CWD = None
with suppress(FileNotFoundError):
    CWD = Path.cwd()
EXTS = ['ini', 'toml', 'yaml', 'json', 'py', 'env']
WRITERS = ['ini', 'toml', 'yaml', 'json', 'py', 'redis', 'vault', 'env']
ENC = default_settings.ENCODING_FOR_DYNACONF

def set_settings(ctx, instance=None):
    """Pick correct settings instance and set it to a global variable."""
    pass

def import__django_settings(django_settings_module):
    """Import the Django settings module from the string importable path."""
    pass

def import_settings(dotted_path):
    """Import settings instance from python dotted path.

    Last item in dotted path must be settings instance.

    Example: import_settings('path.to.settings')
    """
    pass

def split_vars(_vars):
    """Splits values like foo=bar=zaz in {'foo': 'bar=zaz'}"""
    pass

def read_file_in_root_directory(*names, **kwargs):
    """Read a file on root dir."""
    pass

def print_version(ctx, param, value):
    pass

def open_docs(ctx, param, value):
    pass

def show_banner(ctx, param, value):
    """Shows dynaconf awesome banner"""
    pass

@click.group()
@click.option('--version', is_flag=True, callback=print_version, expose_value=False, is_eager=True, help='Show dynaconf version')
@click.option('--docs', is_flag=True, callback=open_docs, expose_value=False, is_eager=True, help='Open documentation in browser')
@click.option('--banner', is_flag=True, callback=show_banner, expose_value=False, is_eager=True, help='Show awesome banner')
@click.option('--instance', '-i', default=None, envvar='INSTANCE_FOR_DYNACONF', help='Custom instance of LazySettings')
@click.pass_context
def main(ctx, instance):
    """Dynaconf - Command Line Interface

    Documentation: https://dynaconf.com/
    """
    pass

@main.command()
@click.option('--format', 'fileformat', '-f', default='toml', type=click.Choice(EXTS))
@click.option('--path', '-p', default=CWD, help='defaults to current directory')
@click.option('--env', '-e', default=None, help='deprecated command (kept for compatibility but unused)')
@click.option('--vars', '_vars', '-v', multiple=True, default=None, help='extra values to write to settings file e.g: `dynaconf init -v NAME=foo -v X=2`')
@click.option('--secrets', '_secrets', '-s', multiple=True, default=None, help='secret key values to be written in .secrets e.g: `dynaconf init -s TOKEN=kdslmflds')
@click.option('--wg/--no-wg', default=True)
@click.option('-y', default=False, is_flag=True)
@click.option('--django', default=os.environ.get('DJANGO_SETTINGS_MODULE'))
@click.pass_context
def init(ctx, fileformat, path, env, _vars, _secrets, wg, y, django):
    """
    Inits a dynaconf project.

    By default it creates a settings.toml and a .secrets.toml
    for [default|development|staging|testing|production|global] envs.

    The format of the files can be changed passing
    --format=yaml|json|ini|py.

    This command must run on the project's root folder or you must pass
    --path=/myproject/root/folder.

    The --env/-e is deprecated (kept for compatibility but unused)
    """
    pass

@main.command(name='get')
@click.argument('key', required=True)
@click.option('--default', '-d', default=empty, help="Default value if settings doesn't exist")
@click.option('--env', '-e', default=None, help='Filters the env to get the values')
@click.option('--unparse', '-u', default=False, help='Unparse data by adding markers such as @none, @int etc..', is_flag=True)
def get(key, default, env, unparse):
    """Returns the raw value for a settings key.

    If result is a dict, list or tuple it is printed as a valid json string.
    """
    pass

@main.command(name='list')
@click.option('--env', '-e', default=None, help='Filters the env to get the values')
@click.option('--key', '-k', default=None, help='Filters a single key')
@click.option('--more', '-m', default=None, help='Pagination more|less style', is_flag=True)
@click.option('--loader', '-l', default=None, help='a loader identifier to filter e.g: toml|yaml')
@click.option('--all', '_all', '-a', default=False, is_flag=True, help='show dynaconf internal settings?')
@click.option('--output', '-o', type=click.Path(writable=True, dir_okay=False), default=None, help='Filepath to write the listed values as json')
@click.option('--output-flat', 'flat', is_flag=True, default=False, help='Output file is flat (do not include [env] name)')
@click.option('--json', '_json', '-j', is_flag=True, default=False, help='Prints out data serialized as JSON')
def _list(env, key, more, loader, _all=False, output=None, flat=False, _json=False):
    """
    Lists user defined settings or all (including internal configs).

    By default, shows only user defined. If `--all` is passed it also shows
    dynaconf internal variables aswell.
    """
    pass

@main.command()
@click.argument('to', required=True, type=click.Choice(WRITERS))
@click.option('--vars', '_vars', '-v', multiple=True, default=None, help='key values to be written e.g: `dynaconf write toml -e NAME=foo -e X=2`')
@click.option('--secrets', '_secrets', '-s', multiple=True, default=None, help='secret key values to be written in .secrets e.g: `dynaconf write toml -s TOKEN=kdslmflds -s X=2`')
@click.option('--path', '-p', default=CWD, help='defaults to current directory/settings.{ext}')
@click.option('--env', '-e', default='default', help='env to write to defaults to DEVELOPMENT for files for external sources like Redis and Vault it will be DYNACONF or the value set in $ENVVAR_PREFIX_FOR_DYNACONF')
@click.option('-y', default=False, is_flag=True)
def write(to, _vars, _secrets, path, env, y):
    """Writes data to specific source."""
    pass

@main.command()
@click.option('--path', '-p', default=CWD, help='defaults to current directory')
def validate(path):
    """
    Validates Dynaconf settings based on provided rules.

    Rules should be defined in dynaconf_validators.toml
    """
    pass
INSPECT_FORMATS = list(builtin_dumpers.keys())

@main.command()
@click.option('--key', '-k', help='Filters result by key.')
@click.option('--env', '-e', help='Filters result by environment on --report-mode=inspect.', default=None)
@click.option('--format', '-f', help='The output format.', default='json', type=click.Choice(INSPECT_FORMATS))
@click.option('--old-first', 'new_first', '-s', help="Invert history sorting to 'old-first' on --report-mode=inspect.", default=True, is_flag=True)
@click.option('--limit', 'history_limit', '-n', default=None, type=int, help='Limits how many history entries are shown on --report-mode=inspect.')
@click.option('--all', '_all', '-a', default=False, is_flag=True, help='Show dynaconf internal settings?')
@click.option('--report-mode', 'report_mode', '-m', default='inspect', type=click.Choice(['inspect', 'debug']))
@click.option('-v', '--verbose', count=True, help='Increase verbosity of the output on --report-mode=debug.')
def inspect(key, env, format, new_first, history_limit, _all, report_mode, verbose):
    """
    Inspect the loading history of the given settings instance.

    Filters by key and environment, otherwise shows all.
    """
    pass
if __name__ == '__main__':
    main()