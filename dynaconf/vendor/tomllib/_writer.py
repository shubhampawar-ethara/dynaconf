from __future__ import annotations
from collections.abc import Generator, Mapping
from datetime import date, datetime, time
from decimal import Decimal
import string
from types import MappingProxyType
from typing import Any, BinaryIO, NamedTuple
ASCII_CTRL = frozenset((chr(i) for i in range(32))) | frozenset(chr(127))
ILLEGAL_BASIC_STR_CHARS = frozenset('"\\') | ASCII_CTRL - frozenset('\t')
BARE_KEY_CHARS = frozenset(string.ascii_letters + string.digits + '-_')
ARRAY_TYPES = (list, tuple)
ARRAY_INDENT = ' ' * 4
MAX_LINE_LENGTH = 100
COMPACT_ESCAPES = MappingProxyType({'\x08': '\\b', '\n': '\\n', '\x0c': '\\f', '\r': '\\r', '"': '\\"', '\\': '\\\\'})

def dump(__obj: dict[str, Any], __fp: BinaryIO, *, multiline_strings: bool=False) -> None:
    pass

def dumps(__obj: dict[str, Any], *, multiline_strings: bool=False) -> str:
    pass

class Context(NamedTuple):
    allow_multiline: bool
    inline_table_cache: dict[int, str]

def gen_table_chunks(table: Mapping[str, Any], ctx: Context, *, name: str, inside_aot: bool=False) -> Generator[str, None, None]:
    pass

def format_literal(obj: object, ctx: Context, *, nest_level: int=0) -> str:
    pass

def format_decimal(obj: Decimal) -> str:
    pass

def format_inline_table(obj: dict, ctx: Context) -> str:
    pass

def format_inline_array(obj: tuple | list, ctx: Context, nest_level: int) -> str:
    pass

def format_key_part(part: str) -> str:
    pass

def format_string(s: str, *, allow_multiline: bool) -> str:
    pass

def is_aot(obj: Any) -> bool:
    """Decides if an object behaves as an array of tables (i.e. a nonempty list
    of dicts)."""
    pass

def is_suitable_inline_table(obj: dict, ctx: Context) -> bool:
    """Use heuristics to decide if the inline-style representation is a good
    choice for a given table."""
    pass