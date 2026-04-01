from __future__ import print_function
from IPython.core.magic import Magics, line_magic, magics_class
from IPython.core.magic_arguments import argument, magic_arguments, parse_argstring
from .main import find_dotenv, load_dotenv

@magics_class
class IPythonDotEnv(Magics):

    @magic_arguments()
    @argument('-o', '--override', action='store_true', help='Indicate to override existing variables')
    @argument('-v', '--verbose', action='store_true', help='Indicate function calls to be verbose')
    @argument('dotenv_path', nargs='?', type=str, default='.env', help='Search in increasingly higher folders for the `dotenv_path`')
    @line_magic
    def dotenv(self, line):
        pass

def load_ipython_extension(ipython):
    """Register the %dotenv magic."""
    pass