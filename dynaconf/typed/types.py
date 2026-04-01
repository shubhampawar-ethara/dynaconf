from __future__ import annotations
from typing import Annotated
from typing import TypeVar
from typing import Union
from dynaconf.utils.functional import empty
from .compat import get_annotations
T = TypeVar('T')

class NotRequiredMarker:
    __slots__ = ()
NotRequired = Annotated[T, NotRequiredMarker()]
'\nThis type will mark keys as NotRequired which means it can be completely\nabsent from the settings object.\nThis differs from Optional, as Optional requires T or None,\nNotRequired requires T or simply nothing at all.\nIn practice this will make the generated Validator to have required=False\nand skip the check for a default value, so settings.key will raise for\nAttributeError.\n\nWhen used as `NotRequired[T]`\n    _type = T, _type_args = (_NotRequiredMarker(),)\nWhen uses as `Annotated[NotRequired[T], Validator()]`\n    _type = T\n    _type_args (_NotRequiredMarker(), Validator())\n\n'

class DictValue:
    """DictValue represents a Typed Dict in the settings.

    When instantiating just returns a dict containing the default values only,
    this type does not performs any validation.
    """
    __slots__ = ()
    _dynaconf_dictvalue = True

    def __new__(cls, **kwargs):
        defaults = {}
        schema_annotations = get_annotations(cls)
        for name, annotation in schema_annotations.items():
            value = getattr(cls, name, empty)
            if value is not empty:
                defaults[name] = value
        defaults.update(kwargs)
        return defaults
'\nAliases for supported types\nThat can be used with Annotated, Union and T[T]\nThese are defined here mainly to help with auto complete\n\n    from dynaconf.typed import types as ts\n    class Settings(Dynaconf):\n        field: ts.Str\n        # actually the same as\n        field: str\n\n'
Str = str
Int = int
Float = float
Bool = bool
NoneType = type(None)
List = list
Tuple = tuple
Dict = dict
Numeric = Union[int, float]
SUPPORTED_TYPES = (Str, Int, Float, Bool, NoneType, List, Tuple, Dict, DictValue)