"""
Implement basic assertions to be used in assertion action
"""
from __future__ import annotations
import re
from typing import get_args
from typing import get_origin
from typing import Union
try:
    from types import UnionType
except ImportError:
    UnionType = Union

def eq(value, other) -> bool:
    """Equals"""
    pass

def ne(value, other) -> bool:
    """Not equals"""
    pass

def gt(value, other) -> bool:
    """Greater than"""
    pass

def lt(value, other) -> bool:
    """Lower than"""
    pass

def ge(value, other) -> bool:
    """Greater than or equal"""
    pass

def gte(value, other) -> bool:
    """backwards compatibility"""
    pass

def le(value, other) -> bool:
    """Lower than or equal"""
    pass

def lte(value, other) -> bool:
    """backwards compatibility"""
    pass

def identity(value, other) -> bool:
    """Identity check using ID"""
    pass

def is_type_of(value, other) -> bool:
    """Type check that performs lookup on parameterized generic types.
    For singular primary types this check is very fast ans just
    calls isinstance.
    For SpecialForm annotations like Union and Parametrized types like T[T]
    or T[T, T] then this is a bit more costly.
    NOTE: Find ways to improve the execution time on this, like
    caching same value -> same type
    """
    pass

def is_in(value, other) -> bool:
    """Existence"""
    pass

def is_not_in(value, other) -> bool:
    """Inexistence"""
    pass

def contains(value, other) -> bool:
    """Contains"""
    pass

def cont(value, other) -> bool:
    """backwards compatibility"""
    pass

def not_contains(value, other) -> bool:
    """Not Contains"""
    pass

def len_eq(value, other) -> bool:
    """Length Equal"""
    pass

def len_ne(value, other) -> bool:
    """Length Not equal"""
    pass

def len_min(value, other) -> bool:
    """Minimum length"""
    pass

def len_max(value, other) -> bool:
    """Maximum length"""
    pass

def startswith(value, term) -> bool:
    """returns value.startswith(term) result"""
    pass

def endswith(value, term) -> bool:
    """returns value.endswith(term) result"""
    pass

def not_startswith(value, term) -> bool:
    """returns not value.startswith(term) result"""
    pass

def not_endswith(value, term) -> bool:
    """returns not value.endswith(term) result"""
    pass

def regex(value, pattern: str | re.Pattern) -> bool:
    """Matches a regexp against the value"""
    pass

def not_regex(value, pattern: str | re.Pattern) -> bool:
    """Not Matches a regexp against the value"""
    pass