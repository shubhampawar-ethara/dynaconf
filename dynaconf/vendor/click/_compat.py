import codecs
import io
import os
import re
import sys
from weakref import WeakKeyDictionary
CYGWIN = sys.platform.startswith('cygwin')
MSYS2 = sys.platform.startswith('win') and 'GCC' in sys.version
APP_ENGINE = 'APPENGINE_RUNTIME' in os.environ and 'Development/' in os.environ.get('SERVER_SOFTWARE', '')
WIN = sys.platform.startswith('win') and (not APP_ENGINE) and (not MSYS2)
DEFAULT_COLUMNS = 80
auto_wrap_for_ansi = None
colorama = None
get_winterm_size = None
_ansi_re = re.compile('\\033\\[[;?0-9]*[a-zA-Z]')

def get_filesystem_encoding():
    pass

def _make_text_stream(stream, encoding, errors, force_readable=False, force_writable=False):
    pass

def is_ascii_encoding(encoding):
    """Checks if a given encoding is ascii."""
    pass

def get_best_encoding(stream):
    """Returns the default stream encoding if not found."""
    pass

class _NonClosingTextIOWrapper(io.TextIOWrapper):

    def __init__(self, stream, encoding, errors, force_readable=False, force_writable=False, **extra):
        self._stream = stream = _FixupStream(stream, force_readable, force_writable)
        super().__init__(stream, encoding, errors, **extra)

    def __del__(self):
        try:
            self.detach()
        except Exception:
            pass

    def isatty(self):
        pass

class _FixupStream:
    """The new io interface needs more from streams than streams
    traditionally implement.  As such, this fix-up code is necessary in
    some circumstances.

    The forcing of readable and writable flags are there because some tools
    put badly patched objects on sys (one such offender are certain version
    of jupyter notebook).
    """

    def __init__(self, stream, force_readable=False, force_writable=False):
        self._stream = stream
        self._force_readable = force_readable
        self._force_writable = force_writable

    def __getattr__(self, name):
        return getattr(self._stream, name)

    def read1(self, size):
        pass

    def readable(self):
        pass

    def writable(self):
        pass

    def seekable(self):
        pass

def is_bytes(x):
    pass

def _is_binary_reader(stream, default=False):
    pass

def _is_binary_writer(stream, default=False):
    pass

def _find_binary_reader(stream):
    pass

def _find_binary_writer(stream):
    pass

def _stream_is_misconfigured(stream):
    """A stream is misconfigured if its encoding is ASCII."""
    pass

def _is_compat_stream_attr(stream, attr, value):
    """A stream attribute is compatible if it is equal to the
    desired value or the desired value is unset and the attribute
    has a value.
    """
    pass

def _is_compatible_text_stream(stream, encoding, errors):
    """Check if a stream's encoding and errors attributes are
    compatible with the desired values.
    """
    pass

def _force_correct_text_stream(text_stream, encoding, errors, is_binary, find_binary, force_readable=False, force_writable=False):
    pass

def _force_correct_text_reader(text_reader, encoding, errors, force_readable=False):
    pass

def _force_correct_text_writer(text_writer, encoding, errors, force_writable=False):
    pass

def get_binary_stdin():
    pass

def get_binary_stdout():
    pass

def get_binary_stderr():
    pass

def get_text_stdin(encoding=None, errors=None):
    pass

def get_text_stdout(encoding=None, errors=None):
    pass

def get_text_stderr(encoding=None, errors=None):
    pass

def filename_to_ui(value):
    pass

def get_strerror(e, default=None):
    pass

def _wrap_io_open(file, mode, encoding, errors):
    """Handles not passing ``encoding`` and ``errors`` in binary mode."""
    pass

def open_stream(filename, mode='r', encoding=None, errors='strict', atomic=False):
    pass

class _AtomicFile:

    def __init__(self, f, tmp_filename, real_filename):
        self._f = f
        self._tmp_filename = tmp_filename
        self._real_filename = real_filename
        self.closed = False

    @property
    def name(self):
        pass

    def close(self, delete=False):
        pass

    def __getattr__(self, name):
        return getattr(self._f, name)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, tb):
        self.close(delete=exc_type is not None)

    def __repr__(self):
        return repr(self._f)

def strip_ansi(value):
    pass

def _is_jupyter_kernel_output(stream):
    pass

def should_strip_ansi(stream=None, color=None):
    pass
if WIN:
    DEFAULT_COLUMNS = 79
    from ._winconsole import _get_windows_console_stream

    def _get_argv_encoding():
        pass
    try:
        import colorama
    except ImportError:
        pass
    else:
        _ansi_stream_wrappers = WeakKeyDictionary()

        def auto_wrap_for_ansi(stream, color=None):
            """This function wraps a stream so that calls through colorama
            are issued to the win32 console API to recolor on demand.  It
            also ensures to reset the colors if a write call is interrupted
            to not destroy the console afterwards.
            """
            pass

        def get_winterm_size():
            pass
else:

    def _get_argv_encoding():
        pass

    def _get_windows_console_stream(f, encoding, errors):
        pass

def term_len(x):
    pass

def isatty(stream):
    pass

def _make_cached_stream_func(src_func, wrapper_func):
    pass
_default_text_stdin = _make_cached_stream_func(lambda: sys.stdin, get_text_stdin)
_default_text_stdout = _make_cached_stream_func(lambda: sys.stdout, get_text_stdout)
_default_text_stderr = _make_cached_stream_func(lambda: sys.stderr, get_text_stderr)
binary_streams = {'stdin': get_binary_stdin, 'stdout': get_binary_stdout, 'stderr': get_binary_stderr}
text_streams = {'stdin': get_text_stdin, 'stdout': get_text_stdout, 'stderr': get_text_stderr}