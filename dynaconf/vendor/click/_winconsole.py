import ctypes
import io
import time
from ctypes import byref
from ctypes import c_char
from ctypes import c_char_p
from ctypes import c_int
from ctypes import c_ssize_t
from ctypes import c_ulong
from ctypes import c_void_p
from ctypes import POINTER
from ctypes import py_object
from ctypes import windll
from ctypes import WINFUNCTYPE
from ctypes.wintypes import DWORD
from ctypes.wintypes import HANDLE
from ctypes.wintypes import LPCWSTR
from ctypes.wintypes import LPWSTR
import msvcrt
from ._compat import _NonClosingTextIOWrapper
try:
    from ctypes import pythonapi
except ImportError:
    pythonapi = None
else:
    PyObject_GetBuffer = pythonapi.PyObject_GetBuffer
    PyBuffer_Release = pythonapi.PyBuffer_Release
c_ssize_p = POINTER(c_ssize_t)
kernel32 = windll.kernel32
GetStdHandle = kernel32.GetStdHandle
ReadConsoleW = kernel32.ReadConsoleW
WriteConsoleW = kernel32.WriteConsoleW
GetConsoleMode = kernel32.GetConsoleMode
GetLastError = kernel32.GetLastError
GetCommandLineW = WINFUNCTYPE(LPWSTR)(('GetCommandLineW', windll.kernel32))
CommandLineToArgvW = WINFUNCTYPE(POINTER(LPWSTR), LPCWSTR, POINTER(c_int))(('CommandLineToArgvW', windll.shell32))
LocalFree = WINFUNCTYPE(ctypes.c_void_p, ctypes.c_void_p)(('LocalFree', windll.kernel32))
STDIN_HANDLE = GetStdHandle(-10)
STDOUT_HANDLE = GetStdHandle(-11)
STDERR_HANDLE = GetStdHandle(-12)
PyBUF_SIMPLE = 0
PyBUF_WRITABLE = 1
ERROR_SUCCESS = 0
ERROR_NOT_ENOUGH_MEMORY = 8
ERROR_OPERATION_ABORTED = 995
STDIN_FILENO = 0
STDOUT_FILENO = 1
STDERR_FILENO = 2
EOF = b'\x1a'
MAX_BYTES_WRITTEN = 32767

class Py_buffer(ctypes.Structure):
    _fields_ = [('buf', c_void_p), ('obj', py_object), ('len', c_ssize_t), ('itemsize', c_ssize_t), ('readonly', c_int), ('ndim', c_int), ('format', c_char_p), ('shape', c_ssize_p), ('strides', c_ssize_p), ('suboffsets', c_ssize_p), ('internal', c_void_p)]
if pythonapi is None:
    get_buffer = None
else:

    def get_buffer(obj, writable=False):
        pass

class _WindowsConsoleRawIOBase(io.RawIOBase):

    def __init__(self, handle):
        self.handle = handle

    def isatty(self):
        pass

class _WindowsConsoleReader(_WindowsConsoleRawIOBase):

    def readable(self):
        pass

    def readinto(self, b):
        pass

class _WindowsConsoleWriter(_WindowsConsoleRawIOBase):

    def writable(self):
        pass

    @staticmethod
    def _get_error_message(errno):
        pass

    def write(self, b):
        pass

class ConsoleStream:

    def __init__(self, text_stream, byte_stream):
        self._text_stream = text_stream
        self.buffer = byte_stream

    @property
    def name(self):
        pass

    def write(self, x):
        pass

    def writelines(self, lines):
        pass

    def __getattr__(self, name):
        return getattr(self._text_stream, name)

    def isatty(self):
        pass

    def __repr__(self):
        return f'<ConsoleStream name={self.name!r} encoding={self.encoding!r}>'

class WindowsChunkedWriter:
    """
    Wraps a stream (such as stdout), acting as a transparent proxy for all
    attribute access apart from method 'write()' which we wrap to write in
    limited chunks due to a Windows limitation on binary console streams.
    """

    def __init__(self, wrapped):
        self.__wrapped = wrapped

    def __getattr__(self, name):
        return getattr(self.__wrapped, name)

    def write(self, text):
        pass

def _get_text_stdin(buffer_stream):
    pass

def _get_text_stdout(buffer_stream):
    pass

def _get_text_stderr(buffer_stream):
    pass
_stream_factories = {0: _get_text_stdin, 1: _get_text_stdout, 2: _get_text_stderr}

def _is_console(f):
    pass

def _get_windows_console_stream(f, encoding, errors):
    pass