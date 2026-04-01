import codecs
import re
from .compat import IS_TYPE_CHECKING, to_text
if IS_TYPE_CHECKING:
    from typing import IO, Iterator, Match, NamedTuple, Optional, Pattern, Sequence, Text, Tuple

def make_regex(string, extra_flags=0):
    pass
_newline = make_regex('(\\r\\n|\\n|\\r)')
_multiline_whitespace = make_regex('\\s*', extra_flags=re.MULTILINE)
_whitespace = make_regex('[^\\S\\r\\n]*')
_export = make_regex('(?:export[^\\S\\r\\n]+)?')
_single_quoted_key = make_regex("'([^']+)'")
_unquoted_key = make_regex('([^=\\#\\s]+)')
_equal_sign = make_regex('(=[^\\S\\r\\n]*)')
_single_quoted_value = make_regex("'((?:\\\\'|[^'])*)'")
_double_quoted_value = make_regex('"((?:\\\\"|[^"])*)"')
_unquoted_value_part = make_regex('([^ \\r\\n]*)')
_comment = make_regex('(?:[^\\S\\r\\n]*#[^\\r\\n]*)?')
_end_of_line = make_regex('[^\\S\\r\\n]*(?:\\r\\n|\\n|\\r|$)')
_rest_of_line = make_regex('[^\\r\\n]*(?:\\r|\\n|\\r\\n)?')
_double_quote_escapes = make_regex('\\\\[\\\\\'\\"abfnrtv]')
_single_quote_escapes = make_regex("\\\\[\\\\']")
try:
    import typing
    Original = typing.NamedTuple('Original', [('string', typing.Text), ('line', int)])
    Binding = typing.NamedTuple('Binding', [('key', typing.Optional[typing.Text]), ('value', typing.Optional[typing.Text]), ('original', Original), ('error', bool)])
except ImportError:
    from collections import namedtuple
    Original = namedtuple('Original', ['string', 'line'])
    Binding = namedtuple('Binding', ['key', 'value', 'original', 'error'])

class Position:

    def __init__(self, chars, line):
        self.chars = chars
        self.line = line

    @classmethod
    def start(cls):
        pass

    def set(self, other):
        pass

    def advance(self, string):
        pass

class Error(Exception):
    pass

class Reader:

    def __init__(self, stream):
        self.string = stream.read()
        self.position = Position.start()
        self.mark = Position.start()

    def has_next(self):
        pass

    def set_mark(self):
        pass

    def get_marked(self):
        pass

    def peek(self, count):
        pass

    def read(self, count):
        pass

    def read_regex(self, regex):
        pass

def decode_escapes(regex, string):
    pass

def parse_key(reader):
    pass

def parse_unquoted_value(reader):
    pass

def parse_value(reader):
    pass

def parse_binding(reader):
    pass

def parse_stream(stream):
    pass