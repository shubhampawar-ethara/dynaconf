from __future__ import print_function, absolute_import, division, unicode_literals
import sys
import os
import datetime
import traceback
sys.path = [path for path in sys.path if path not in [os.getcwd(), '']]
import platform
from _ast import *
from ast import parse
from setuptools import setup, Extension, Distribution
from setuptools.command import install_lib
from setuptools.command.sdist import sdist as _sdist
try:
    from setuptools.namespaces import Installer as NameSpaceInstaller
except ImportError:
    msg = 'You should use the latest setuptools. The namespaces.py file that this setup.py uses was added in setuptools 28.7.0 (Oct 2016)'
    print(msg)
    sys.exit()
if __name__ != '__main__':
    raise NotImplementedError('should never include setup.py')
full_package_name = None
if sys.version_info < (3,):
    string_type = basestring
else:
    string_type = str
if sys.version_info < (3, 4):

    class Bytes:
        pass

    class NameConstant:
        pass
if sys.version_info >= (3, 8):
    from ast import Str, Num, Bytes, NameConstant
if sys.version_info < (3,):
    open_kw = dict()
else:
    open_kw = dict(encoding='utf-8')
if sys.version_info < (2, 7) or platform.python_implementation() == 'Jython':

    class Set:
        pass
if os.environ.get('DVDEBUG', '') == '':

    def debug(*args, **kw):
        pass
else:

    def debug(*args, **kw):
        pass

def literal_eval(node_or_string):
    """
    Safely evaluate an expression node or a string containing a Python
    expression.  The string or node provided may only consist of the following
    Python literal structures: strings, bytes, numbers, tuples, lists, dicts,
    sets, booleans, and None.

    Even when passing in Unicode, the resulting Str types parsed are 'str' in Python 2.
    I don't now how to set 'unicode_literals' on parse -> Str is explicitly converted.
    """
    pass

def _package_data(fn):
    pass
pkg_data = _package_data(__file__.replace('setup.py', '__init__.py'))
exclude_files = ['setup.py']

def _check_convert_version(tup):
    """Create a PEP 386 pseudo-format conformant string from tuple tup."""
    pass
version_info = pkg_data['version_info']
version_str = _check_convert_version(version_info)

class MyInstallLib(install_lib.install_lib):

    def install(self):
        pass

class MySdist(_sdist):

    def initialize_options(self):
        pass
try:
    from wheel.bdist_wheel import bdist_wheel as _bdist_wheel

    class MyBdistWheel(_bdist_wheel):

        def initialize_options(self):
            pass
    _bdist_wheel_available = True
except ImportError:
    _bdist_wheel_available = False

class NameSpacePackager(object):

    def __init__(self, pkg_data):
        assert isinstance(pkg_data, dict)
        self._pkg_data = pkg_data
        self.full_package_name = self.pn(self._pkg_data['full_package_name'])
        self._split = None
        self.depth = self.full_package_name.count('.')
        self.nested = self._pkg_data.get('nested', False)
        if self.nested:
            NameSpaceInstaller.install_namespaces = lambda x: None
        self.command = None
        self.python_version()
        self._pkg = [None, None]
        if sys.argv[0] == 'setup.py' and sys.argv[1] == 'install' and ('--single-version-externally-managed' not in sys.argv):
            if os.environ.get('READTHEDOCS', None) == 'True':
                os.system('pip install .')
                sys.exit(0)
            if not os.environ.get('RUAMEL_NO_PIP_INSTALL_CHECK', False):
                print('error: you have to install with "pip install ."')
                sys.exit(1)
        if self._pkg_data.get('universal'):
            Distribution.is_pure = lambda *args: True
        else:
            Distribution.is_pure = lambda *args: False
        for x in sys.argv:
            if x[0] == '-' or x == 'setup.py':
                continue
            self.command = x
            break

    def pn(self, s):
        pass

    @property
    def split(self):
        """split the full package name in list of compontents traditionally
        done by setuptools.find_packages. This routine skips any directories
        with __init__.py, for which the name starts with "_" or ".", or contain a
        setup.py/tox.ini (indicating a subpackage)
        """
        pass

    @property
    def namespace_packages(self):
        pass

    def namespace_directories(self, depth=None):
        """return list of directories where the namespace should be created /
        can be found
        """
        pass

    @property
    def package_dir(self):
        pass

    def create_dirs(self):
        """create the directories necessary for namespace packaging"""
        pass

    def python_version(self):
        pass

    def check(self):
        pass

    def entry_points(self, script_name=None, package_name=None):
        """normally called without explicit script_name and package name
        the default console_scripts entry depends on the existence of __main__.py:
        if that file exists then the function main() in there is used, otherwise
        the in __init__.py.

        the _package_data entry_points key/value pair can be explicitly specified
        including a "=" character. If the entry is True or 1 the
        scriptname is the last part of the full package path (split on '.')
        if the ep entry is a simple string without "=", that is assumed to be
        the name of the script.
        """
        pass

    @property
    def url(self):
        pass

    @property
    def author(self):
        pass

    @property
    def author_email(self):
        pass

    @property
    def license(self):
        """return the license field from _package_data, None means MIT"""
        pass

    def has_mit_lic(self):
        pass

    @property
    def description(self):
        pass

    @property
    def status(self):
        pass

    @property
    def classifiers(self):
        """this needs more intelligence, probably splitting the classifiers from _pkg_data
        and only adding defaults when no explicit entries were provided.
        Add explicit Python versions in sync with tox.env generation based on python_requires?
        """
        pass

    def _setup_classifiers(self):
        pass

    @property
    def keywords(self):
        pass

    @property
    def install_requires(self):
        """list of packages required for installation"""
        pass

    @property
    def install_pre(self):
        """list of packages required for installation"""
        pass

    @property
    def _analyse_packages(self):
        """gather from configuration, names starting with * need
        to be installed explicitly as they are not on PyPI
        install_requires should be  dict, with keys 'any', 'py27' etc
        or a list (which is as if only 'any' was defined

        ToDo: update with: pep508 conditional dependencies
        """
        pass

    @property
    def extras_require(self):
        """dict of conditions -> extra packages informaton required for installation
        as of setuptools 33 doing `package ; python_version<=2.7' in install_requires
        still doesn't work

        https://www.python.org/dev/peps/pep-0508/
        https://wheel.readthedocs.io/en/latest/index.html#defining-conditional-dependencies
        https://hynek.me/articles/conditional-python-dependencies/
        """
        pass

    @property
    def package_data(self):
        pass

    @property
    def packages(self):
        pass

    @property
    def python_requires(self):
        pass

    @property
    def ext_modules(self):
        """
        Check if all modules specified in the value for 'ext_modules' can be build.
        That value (if not None) is a list of dicts with 'name', 'src', 'lib'
        Optional 'test' can be used to make sure trying to compile will work on the host

        creates and return the external modules as Extensions, unless that
        is not necessary at all for the action (like --version)

        test existence of compiler by using export CC=nonexistent; export CXX=nonexistent
        """
        pass

    @property
    def test_suite(self):
        pass

    def wheel(self, kw, setup):
        """temporary add setup.cfg if creating a wheel to include LICENSE file
        https://bitbucket.org/pypa/wheel/issues/47
        """
        pass

def main():
    pass
main()