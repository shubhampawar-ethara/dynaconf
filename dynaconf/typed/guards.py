from dynaconf.utils.functional import empty
from dynaconf.validator import Validator as BaseValidator
from dynaconf.validator_conditions import is_type_of
from . import exceptions as ex
from . import types as ty
from . import utils as ut

def raise_for_invalid_annotated_args(full_name, _type, _type_args) -> None:
    pass

def raise_for_invalid_amount_of_enclosed_types(full_name, _type, inner_type, more_types) -> None:
    """Decided to consider only the first enclosed type
    which means list[T] is allowed, but list[T, T] not
    This is subject to change in future.
    """
    pass

def raise_for_unsupported_type(full_name, _type, _type_args, annotation):
    pass

def raise_for_optional_without_none(full_name, _type, _type_args, default_value, annotation):
    pass

def raise_for_invalid_class_variable(cls):
    """typed.Dynaconf only allows typed variables or dynaconf_options attr"""
    pass

def raise_for_invalid_default_type(full_name, value, other):
    pass