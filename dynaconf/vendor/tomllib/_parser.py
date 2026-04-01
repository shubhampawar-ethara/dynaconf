from __future__ import annotations
from collections.abc import Iterable
import string
from types import MappingProxyType
from typing import Any, BinaryIO, NamedTuple
from ._re import RE_DATETIME, RE_LOCALTIME, RE_NUMBER, match_to_datetime, match_to_localtime, match_to_number
from ._types import Key, ParseFloat, Pos
ASCII_CTRL = frozenset((chr(i) for i in range(32))) | frozenset(chr(127))
ILLEGAL_BASIC_STR_CHARS = ASCII_CTRL - frozenset('\t')
ILLEGAL_MULTILINE_BASIC_STR_CHARS = ASCII_CTRL - frozenset('\t\n')
ILLEGAL_LITERAL_STR_CHARS = ILLEGAL_BASIC_STR_CHARS
ILLEGAL_MULTILINE_LITERAL_STR_CHARS = ILLEGAL_MULTILINE_BASIC_STR_CHARS
ILLEGAL_COMMENT_CHARS = ILLEGAL_BASIC_STR_CHARS
TOML_WS = frozenset(' \t')
TOML_WS_AND_NEWLINE = TOML_WS | frozenset('\n')
BARE_KEY_CHARS = frozenset(string.ascii_letters + string.digits + '-_')
KEY_INITIAL_CHARS = BARE_KEY_CHARS | frozenset('"\'')
HEXDIGIT_CHARS = frozenset(string.hexdigits)
BASIC_STR_ESCAPE_REPLACEMENTS = MappingProxyType({'\\b': '\x08', '\\t': '\t', '\\n': '\n', '\\f': '\x0c', '\\r': '\r', '\\"': '"', '\\\\': '\\'})

class TOMLDecodeError(ValueError):
    """An error raised if a document is not valid TOML."""

def load(fp: BinaryIO, /, *, parse_float: ParseFloat=float) -> dict[str, Any]:
    """Parse TOML from a binary file object."""
    pass

def loads(s: str, /, *, parse_float: ParseFloat=float) -> dict[str, Any]:
    """Parse TOML from a string."""
    pass

class Flags:
    """Flags that map to parsed keys/namespaces."""
    FROZEN = 0
    EXPLICIT_NEST = 1

    def __init__(self) -> None:
        self._flags: dict[str, dict] = {}
        self._pending_flags: set[tuple[Key, int]] = set()

    def add_pending(self, key: Key, flag: int) -> None:
        pass

    def finalize_pending(self) -> None:
        pass

    def unset_all(self, key: Key) -> None:
        pass

    def set(self, key: Key, flag: int, *, recursive: bool) -> None:
        pass

    def is_(self, key: Key, flag: int) -> bool:
        pass

class NestedDict:

    def __init__(self) -> None:
        self.dict: dict[str, Any] = {}

    def get_or_create_nest(self, key: Key, *, access_lists: bool=True) -> dict:
        pass

    def append_nest_to_list(self, key: Key) -> None:
        pass

class Output(NamedTuple):
    data: NestedDict
    flags: Flags

def skip_chars(src: str, pos: Pos, chars: Iterable[str]) -> Pos:
    pass

def skip_until(src: str, pos: Pos, expect: str, *, error_on: frozenset[str], error_on_eof: bool) -> Pos:
    pass

def skip_comment(src: str, pos: Pos) -> Pos:
    pass

def skip_comments_and_array_ws(src: str, pos: Pos) -> Pos:
    pass

def create_dict_rule(src: str, pos: Pos, out: Output) -> tuple[Pos, Key]:
    pass

def create_list_rule(src: str, pos: Pos, out: Output) -> tuple[Pos, Key]:
    pass

def key_value_rule(src: str, pos: Pos, out: Output, header: Key, parse_float: ParseFloat) -> Pos:
    pass

def parse_key_value_pair(src: str, pos: Pos, parse_float: ParseFloat) -> tuple[Pos, Key, Any]:
    pass

def parse_key(src: str, pos: Pos) -> tuple[Pos, Key]:
    pass

def parse_key_part(src: str, pos: Pos) -> tuple[Pos, str]:
    pass

def parse_one_line_basic_str(src: str, pos: Pos) -> tuple[Pos, str]:
    pass

def parse_array(src: str, pos: Pos, parse_float: ParseFloat) -> tuple[Pos, list]:
    pass

def parse_inline_table(src: str, pos: Pos, parse_float: ParseFloat) -> tuple[Pos, dict]:
    pass

def parse_basic_str_escape(src: str, pos: Pos, *, multiline: bool=False) -> tuple[Pos, str]:
    pass

def parse_basic_str_escape_multiline(src: str, pos: Pos) -> tuple[Pos, str]:
    pass

def parse_hex_char(src: str, pos: Pos, hex_len: int) -> tuple[Pos, str]:
    pass

def parse_literal_str(src: str, pos: Pos) -> tuple[Pos, str]:
    pass

def parse_multiline_str(src: str, pos: Pos, *, literal: bool) -> tuple[Pos, str]:
    pass

def parse_basic_str(src: str, pos: Pos, *, multiline: bool) -> tuple[Pos, str]:
    pass

def parse_value(src: str, pos: Pos, parse_float: ParseFloat) -> tuple[Pos, Any]:
    pass

def suffixed_err(src: str, pos: Pos, msg: str) -> TOMLDecodeError:
    """Return a `TOMLDecodeError` where error message is suffixed with
    coordinates in source."""
    pass

def is_unicode_scalar_value(codepoint: int) -> bool:
    pass

def make_safe_parse_float(parse_float: ParseFloat) -> ParseFloat:
    """A decorator to make `parse_float` safe.

    `parse_float` must not return dicts or lists, because these types
    would be mixed with parsed TOML tables and arrays, thus confusing
    the parser. The returned decorated callable raises `ValueError`
    instead of returning illegal types.
    """
    pass