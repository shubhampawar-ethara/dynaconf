import os
import sys
from subprocess import Popen
try:
    from dynaconf.vendor import click
except ImportError:
    sys.stderr.write('It seems python-dotenv is not installed with cli option. \nRun pip install "python-dotenv[cli]" to fix this.')
    sys.exit(1)
from .compat import IS_TYPE_CHECKING, to_env
from .main import dotenv_values, get_key, set_key, unset_key
from .version import __version__
if IS_TYPE_CHECKING:
    from typing import Any, List, Dict

@click.group()
@click.option('-f', '--file', default=os.path.join(os.getcwd(), '.env'), type=click.Path(exists=True), help='Location of the .env file, defaults to .env file in current working directory.')
@click.option('-q', '--quote', default='always', type=click.Choice(['always', 'never', 'auto']), help='Whether to quote or not the variable values. Default mode is always. This does not affect parsing.')
@click.version_option(version=__version__)
@click.pass_context
def cli(ctx, file, quote):
    """This script is used to set, get or unset values from a .env file."""
    pass

@cli.command()
@click.pass_context
def list(ctx):
    """Display all the stored key/value."""
    pass

@cli.command()
@click.pass_context
@click.argument('key', required=True)
@click.argument('value', required=True)
def set(ctx, key, value):
    """Store the given key/value."""
    pass

@cli.command()
@click.pass_context
@click.argument('key', required=True)
def get(ctx, key):
    """Retrieve the value for the given key."""
    pass

@cli.command()
@click.pass_context
@click.argument('key', required=True)
def unset(ctx, key):
    """Removes the given key."""
    pass

@cli.command(context_settings={'ignore_unknown_options': True})
@click.pass_context
@click.argument('commandline', nargs=-1, type=click.UNPROCESSED)
def run(ctx, commandline):
    """Run command with environment variables present."""
    pass

def run_command(command, env):
    """Run command in sub process.

    Runs the command in a sub process with the variables from `env`
    added in the current environment variables.

    Parameters
    ----------
    command: List[str]
        The command and it's parameters
    env: Dict
        The additional environment variables

    Returns
    -------
    int
        The return code of the command

    """
    pass
if __name__ == '__main__':
    cli()