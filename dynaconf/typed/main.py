from __future__ import annotations
import sys
from dataclasses import asdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from typing import cast
from dynaconf.base import LazySettings
from dynaconf.base import Settings as BaseDynaconfSettings
from dynaconf.utils.functional import Empty
from dynaconf.utils.functional import empty
from dynaconf.validator import Validator as BaseValidator
from . import guards as gu
from . import types as ty
from . import utils as ut
from .compat import get_annotations
if sys.version_info < (3, 10):
    dclass_args: dict[str, Any] = {}
else:
    dclass_args = {'kw_only': True}

@dataclass(**dclass_args)
class Options:
    """Options to configure the initialization of typed.Dynaconf Object.

    All options are just bypassed to the Dynaconf `__init__` method,
    except those starting with `_`.

    Options starting with `_` are only used on `__new__` when building the
    new Dynaconf object, those values assumes opinionated defaults and rarely
    needs to be changed.
    """
    env: str | type = Empty
    environments: bool | type = Empty
    envvar_prefix: str | type = Empty
    env_switcher: str | type = Empty
    root_path: str | Path | type = Empty
    settings_files: list[str] | type = Empty
    settings_file: str | type = Empty
    load_dotenv: bool | type = Empty
    _trigger_validation: bool = True

    def as_dict(self):
        pass

class Dynaconf(BaseDynaconfSettings):
    """Interface to create an instance of Dynaconf based on typing.

    This class is a builder for a new instance of Dynaconf with validators
    and default values extracted from subclass type annotations and attributes.
    """
    dynaconf_options: Options

    def __new__(cls, *args, **kwargs):
        gu.raise_for_invalid_class_variable(cls)
        options = getattr(cls, 'dynaconf_options', Options())
        if not isinstance(options, Options):
            raise TypeError('dynaconf_options must be an instance of `Options`')
        defaults, validators = extract_defaults_and_validators_from_typing(cls)
        passed_in_validators = kwargs.pop('validators', [])
        validators += passed_in_validators
        init_options = options.as_dict()
        merged_defaults = ut.dict_merge(defaults, kwargs)
        init_options.update(merged_defaults)
        if kwargs.pop('_debug_mode', None):
            ut.dump_debug_info(init_options, validators)
        new_cls = LazySettings(*args, **init_options)
        new_cls.__annotations__ = cls.__annotations__
        if validators:
            new_cls.validators.register(*validators)
        if options._trigger_validation:
            new_cls.validators.validate_all()
        return cast(cls, new_cls)

def extract_defaults_and_validators_from_typing(schema_cls, path: tuple | None=None) -> tuple[dict, list]:
    """Extract defaults and validators from class type annotations."""
    pass