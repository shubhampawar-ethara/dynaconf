from __future__ import annotations
from typing import Annotated
from typing import Callable
from typing import get_args
from typing import get_origin
from typing import Union
from dynaconf.base import Settings as BaseDynaconfSettings
from dynaconf.validator import Validator as BaseValidator
from . import types as ty
from .compat import UnionType

def get_all_enclosed_types(inner_type):
    pass

def get_type_name(_type):
    pass

def get_type_and_args(annotation) -> tuple:
    """From annotation name: T[T, args] extract type, args."""
    pass

def is_notrequired(annotation):
    pass

def is_annotated(annotation):
    pass

def is_dict_value(annotation):
    pass

def is_enclosed_list(_type, _type_args):
    pass

def is_union(annotation) -> bool:
    """Tell if an annotation is strictly Union."""
    pass

def is_optional(annotation) -> bool:
    """Tell if an annotation is strictly typing.Optional or Union[**, None]"""
    pass

def is_type(value) -> bool:
    pass

def condition_factory_for_list_items(validators, prefix, _type) -> Callable:
    """takes _type: T, generates a function to validate a value against it"""
    pass

def dict_merge(d1: dict, d2: dict) -> dict:
    """Takes two dictionaries d1 and d2 and merges their data

    Example:

        >>> d1 = {'name': 'John', 'profile': {'group': 1, 'team': 42}}
        >>> d2 = {'profile': {'username': 'jj', 'group': 2}}
        >>> d3 = dict_merge(d1, d2)
        >>> d3 == {'name': 'John', 'profile': {'group': 2, 'team': 42, 'username': 'jj'}}
    """
    pass

def dump_debug_info(init_options, validators):
    """Debug utility to be removed later"""
    pass