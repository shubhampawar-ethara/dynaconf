"""
This module contains implementations for the termui module. To keep the
import time of Click down, some infrequently used functionality is
placed in this module and only imported as needed.
"""
import contextlib
import math
import os
import sys
import time
from ._compat import _default_text_stdout
from ._compat import CYGWIN
from ._compat import get_best_encoding
from ._compat import isatty
from ._compat import open_stream
from ._compat import strip_ansi
from ._compat import term_len
from ._compat import WIN
from .exceptions import ClickException
from .utils import echo
if os.name == 'nt':
    BEFORE_BAR = '\r'
    AFTER_BAR = '\n'
else:
    BEFORE_BAR = '\r\x1b[?25l'
    AFTER_BAR = '\x1b[?25h\n'

def _length_hint(obj):
    """Returns the length hint of an object."""
    pass

class ProgressBar:

    def __init__(self, iterable, length=None, fill_char='#', empty_char=' ', bar_template='%(bar)s', info_sep='  ', show_eta=True, show_percent=None, show_pos=False, item_show_func=None, label=None, file=None, color=None, width=30):
        self.fill_char = fill_char
        self.empty_char = empty_char
        self.bar_template = bar_template
        self.info_sep = info_sep
        self.show_eta = show_eta
        self.show_percent = show_percent
        self.show_pos = show_pos
        self.item_show_func = item_show_func
        self.label = label or ''
        if file is None:
            file = _default_text_stdout()
        self.file = file
        self.color = color
        self.width = width
        self.autowidth = width == 0
        if length is None:
            length = _length_hint(iterable)
        if iterable is None:
            if length is None:
                raise TypeError('iterable or length is required')
            iterable = range(length)
        self.iter = iter(iterable)
        self.length = length
        self.length_known = length is not None
        self.pos = 0
        self.avg = []
        self.start = self.last_eta = time.time()
        self.eta_known = False
        self.finished = False
        self.max_width = None
        self.entered = False
        self.current_item = None
        self.is_hidden = not isatty(self.file)
        self._last_line = None
        self.short_limit = 0.5

    def __enter__(self):
        self.entered = True
        self.render_progress()
        return self

    def __exit__(self, exc_type, exc_value, tb):
        self.render_finish()

    def __iter__(self):
        if not self.entered:
            raise RuntimeError('You need to use progress bars in a with block.')
        self.render_progress()
        return self.generator()

    def __next__(self):
        return next(iter(self))

    def is_fast(self):
        pass

    def render_finish(self):
        pass

    @property
    def pct(self):
        pass

    @property
    def time_per_iteration(self):
        pass

    @property
    def eta(self):
        pass

    def format_eta(self):
        pass

    def format_pos(self):
        pass

    def format_pct(self):
        pass

    def format_bar(self):
        pass

    def format_progress_line(self):
        pass

    def render_progress(self):
        pass

    def make_step(self, n_steps):
        pass

    def update(self, n_steps, current_item=None):
        """Update the progress bar by advancing a specified number of
        steps, and optionally set the ``current_item`` for this new
        position.

        :param n_steps: Number of steps to advance.
        :param current_item: Optional item to set as ``current_item``
            for the updated position.

        .. versionadded:: 8.0
            Added the ``current_item`` optional parameter.
        """
        pass

    def finish(self):
        pass

    def generator(self):
        """Return a generator which yields the items added to the bar
        during construction, and updates the progress bar *after* the
        yielded block returns.
        """
        pass

def pager(generator, color=None):
    """Decide what method to use for paging through text."""
    pass

def _pipepager(generator, cmd, color):
    """Page through text by feeding it to another program.  Invoking a
    pager through this might support colors.
    """
    pass

def _tempfilepager(generator, cmd, color):
    """Page through text by invoking a program on a temporary file."""
    pass

def _nullpager(stream, generator, color):
    """Simply print unformatted text.  This is the ultimate fallback."""
    pass

class Editor:

    def __init__(self, editor=None, env=None, require_save=True, extension='.txt'):
        self.editor = editor
        self.env = env
        self.require_save = require_save
        self.extension = extension

    def get_editor(self):
        pass

    def edit_file(self, filename):
        pass

    def edit(self, text):
        pass

def open_url(url, wait=False, locate=False):
    pass

def _translate_ch_to_exc(ch):
    pass
if WIN:
    import msvcrt

    @contextlib.contextmanager
    def raw_terminal():
        pass

    def getchar(echo):
        pass
else:
    import tty
    import termios

    @contextlib.contextmanager
    def raw_terminal():
        pass

    def getchar(echo):
        pass