import datetime
import io
from os import linesep
import re
import sys
from .tz import TomlTz
if sys.version_info < (3,):
    _range = xrange
else:
    unicode = str
    _range = range
    basestring = str
    unichr = chr

def _detect_pathlib_path(p):
    pass

def _ispath(p):
    pass

def _getpath(p):
    pass
try:
    FNFError = FileNotFoundError
except NameError:
    FNFError = IOError
TIME_RE = re.compile('([0-9]{2}):([0-9]{2}):([0-9]{2})(\\.([0-9]{3,6}))?')

class TomlDecodeError(ValueError):
    """Base toml Exception / Error."""

    def __init__(self, msg, doc, pos):
        lineno = doc.count('\n', 0, pos) + 1
        colno = pos - doc.rfind('\n', 0, pos)
        emsg = '{} (line {} column {} char {})'.format(msg, lineno, colno, pos)
        ValueError.__init__(self, emsg)
        self.msg = msg
        self.doc = doc
        self.pos = pos
        self.lineno = lineno
        self.colno = colno
_number_with_underscores = re.compile('([0-9])(_([0-9]))*')

class CommentValue(object):

    def __init__(self, val, comment, beginline, _dict):
        self.val = val
        separator = '\n' if beginline else ' '
        self.comment = separator + comment
        self._dict = _dict

    def __getitem__(self, key):
        return self.val[key]

    def __setitem__(self, key, value):
        self.val[key] = value

    def dump(self, dump_value_func):
        pass

def _strictly_valid_num(n):
    pass

def load(f, _dict=dict, decoder=None):
    """Parses named file or files as toml and returns a dictionary

    Args:
        f: Path to the file to open, array of files to read into single dict
           or a file descriptor
        _dict: (optional) Specifies the class of the returned toml dictionary
        decoder: The decoder to use

    Returns:
        Parsed toml file represented as a dictionary

    Raises:
        TypeError -- When f is invalid type
        TomlDecodeError: Error while decoding toml
        IOError / FileNotFoundError -- When an array with no valid (existing)
        (Python 2 / Python 3)          file paths is passed
    """
    pass
_groupname_re = re.compile('^[A-Za-z0-9_-]+$')

def loads(s, _dict=dict, decoder=None):
    """Parses string as toml

    Args:
        s: String to be parsed
        _dict: (optional) Specifies the class of the returned toml dictionary

    Returns:
        Parsed toml file represented as a dictionary

    Raises:
        TypeError: When a non-string is passed
        TomlDecodeError: Error while decoding toml
    """
    pass

def _load_date(val):
    pass

def _load_unicode_escapes(v, hexbytes, prefix):
    pass
_escapes = ['0', 'b', 'f', 'n', 'r', 't', '"']
_escapedchars = ['\x00', '\x08', '\x0c', '\n', '\r', '\t', '"']
_escape_to_escapedchars = dict(zip(_escapes, _escapedchars))

def _unescape(v):
    """Unescape characters in a TOML string."""
    pass

class InlineTableDict(object):
    """Sentinel subclass of dict for inline tables."""

class TomlDecoder(object):

    def __init__(self, _dict=dict):
        self._dict = _dict

    def get_empty_table(self):
        pass

    def get_empty_inline_table(self):
        pass

    def load_inline_object(self, line, currentlevel, multikey=False, multibackslash=False):
        pass

    def _get_split_on_quotes(self, line):
        pass

    def load_line(self, line, currentlevel, multikey, multibackslash):
        pass

    def _load_line_multiline_str(self, p):
        pass

    def load_value(self, v, strictly_valid=True):
        pass

    def bounded_string(self, s):
        pass

    def _load_array_isstrarray(self, a):
        pass

    def load_array(self, a):
        pass

    def preserve_comment(self, line_no, key, comment, beginline):
        pass

    def embed_comments(self, idx, currentlevel):
        pass

class TomlPreserveCommentDecoder(TomlDecoder):

    def __init__(self, _dict=dict):
        self.saved_comments = {}
        super(TomlPreserveCommentDecoder, self).__init__(_dict)

    def preserve_comment(self, line_no, key, comment, beginline):
        pass

    def embed_comments(self, idx, currentlevel):
        pass