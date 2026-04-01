from __future__ import annotations
from collections import defaultdict
from collections.abc import Sequence
from contextlib import suppress
from copy import deepcopy
from itertools import chain
from types import MappingProxyType
from typing import Any
from typing import Callable
from typing import get_args
from typing import TYPE_CHECKING
from dynaconf import validator_conditions
from dynaconf.utils import ensure_a_list
from dynaconf.utils.functional import empty
from dynaconf.utils.parse_conf import Lazy
if TYPE_CHECKING:
    from dynaconf.base import LazySettings
    from dynaconf.base import Settings
DEFAULT_CAST = lambda value: value
EQUALITY_ATTRS = ('names', 'must_exist', 'when', 'condition', 'operations', 'envs', 'cast')

class ValidationError(Exception):
    """Raised when a validation fails"""

    def __init__(self, message: str, *args, **kwargs):
        self.details = kwargs.pop('details', [])
        super().__init__(message, *args, **kwargs)
        self.message = message

class Validator:
    """Validators are conditions attached to settings variables names
    or patterns::

        Validator('MESSAGE', must_exist=True, eq='Hello World')

    The above ensure MESSAGE is available in default env and
    is equal to 'Hello World'

    `names` are a one (or more) names or patterns::

        Validator('NAME')
        Validator('NAME', 'OTHER_NAME', 'EVEN_OTHER')
        Validator(r'^NAME', r'OTHER./*')

    The `operations` are::

        eq: value == other
        ne: value != other
        gt: value > other
        lt: value < other
        gte: value >= other
        lte: value <= other
        is_type_of: isinstance(value, type)
        is_in:  value in sequence
        is_not_in: value not in sequence
        identity: value is other
        cont: contain value in
        len_eq: len(value) == other
        len_ne: len(value) != other
        len_min: len(value) > other
        len_max: len(value) < other
        startswith: value.startswith(term)
        endswith:  value.endswith(term)

    `env` is which env to be checked, can be a list or
    default is used.

    `when` holds a validator and its return decides if validator runs or not::

        Validator('NAME', must_exist=True, when=Validator('OTHER', eq=2))
        # NAME is required only if OTHER eq to 2
        # When the very first thing to be performed when passed.
        # if no env is passed to `when` it is inherited

    `must_exist` is alias to `required` requirement. (executed after when)::

       settings.get(value, empty) returns non empty

    condition is a callable to be executed and return boolean::

       Validator('NAME', condition=lambda x: x == 1)
       # it is executed before operations.

    """
    default_messages = MappingProxyType({'must_exist_true': '{name} is required in env {env}', 'must_exist_false': '{name} cannot exists in env {env}', 'condition': '{name} invalid for {function}({value}) in env {env}', 'operations': '{name} must {operation} {op_value} but it is {value} in env {env}', 'combined': 'combined validators failed {errors}'})

    def __init__(self, *names: str, must_exist: bool | None=None, required: bool | None=None, condition: Callable[[Any], bool] | None=None, when: Validator | None=None, env: str | Sequence[str] | None=None, messages: dict[str, str] | None=None, cast: Callable[[Any], Any] | None=None, default: Any | Callable[[Any, Validator], Any] | None=empty, description: str | None=None, apply_default_on_none: bool | None=False, items_validators: list[Validator] | None=None, **operations: Any) -> None:
        self.messages = dict(self.default_messages)
        if messages:
            self.messages.update(messages)
        if when is not None and (not isinstance(when, Validator)):
            raise TypeError('when must be Validator instance')
        if condition is not None and (not callable(condition)):
            raise TypeError('condition must be callable')
        self.should_call_lazy = not all((default, isinstance(default, Lazy), not must_exist, not required, not cast, not items_validators, not operations))
        self.names = names
        self.must_exist = must_exist if must_exist is not None else required
        self.condition = condition
        self.when = when
        self.cast = cast or DEFAULT_CAST
        self.operations = operations
        self.default = default
        self.description = description
        self.envs: Sequence[str] | None = None
        self.apply_default_on_none = apply_default_on_none
        self.items_validators = items_validators or []
        if isinstance(env, str):
            self.envs = [env]
        elif isinstance(env, (list, tuple)):
            self.envs = env

    def __repr__(self):
        _repr = f'{self.__class__.__name__}('
        _elements = []
        if len(self.names) > 1:
            _elements.append(f'{list(self.names)}')
        elif self.names:
            _elements.append(f"'{self.names[0]}'")
        if self.is_type_of:
            type_name = str(self.is_type_of)
            if not get_args(self.is_type_of):
                with suppress(Exception):
                    type_name = str(self.is_type_of).replace("<class '", '').replace("'>", '').strip("<>'").split('.')[-1]
            _elements.append(f'type={type_name}')
        if self.must_exist is not None:
            _elements.append(f'required={self.must_exist}')
        operations = {k: v for k, v in self.operations.items() if k != 'is_type_of'}
        if operations:
            _elements.append(f'operations={self.operations}')
        if self.cast is not DEFAULT_CAST:
            _elements.append(f'cast={self.cast}')
        if self.condition:
            _elements.append(f'condition={self.condition}')
        if self.envs:
            _elements.append(f'env={self.envs}')
        if self.when:
            _elements.append(f'when={self.when}')
        if self.items_validators:
            _elements.append(f'items_validators={self.items_validators}')
        _repr += ', '.join(_elements)
        _repr += ')'
        return _repr

    @property
    def required(self) -> bool:
        pass

    @required.setter
    def required(self, value: bool):
        pass

    @property
    def is_type_of(self):
        pass

    @is_type_of.setter
    def is_type_of(self, value):
        pass

    def __or__(self, other: Validator) -> CombinedValidator:
        return OrValidator(self, other, description=self.description)

    def __and__(self, other: Validator) -> CombinedValidator:
        return AndValidator(self, other, description=self.description)

    def __eq__(self, other: object) -> bool:
        if self is other:
            return True
        if type(self).__name__ != type(other).__name__:
            return False
        identical_attrs = (getattr(self, attr) == getattr(other, attr) for attr in EQUALITY_ATTRS)
        if all(identical_attrs):
            return True
        return False

    def validate(self, settings: Settings | dict, only: str | Sequence | None=None, exclude: str | Sequence | None=None, only_current_env: bool=False, variable_path: tuple | None=None) -> None:
        """Raise ValidationError if invalid"""
        pass

    def _validate_names(self, settings: Settings | dict, env: str | None=None, only: str | Sequence | None=None, exclude: str | Sequence | None=None, variable_path: tuple | None=None) -> None:
        pass

    def _validate_internal_items(self, value: Any, name: str, variable_path: tuple | None=None):
        """Validate internal items of a data structure."""
        pass

class CombinedValidator(Validator):

    def __init__(self, validator_a: Validator, validator_b: Validator, *args: Any, **kwargs: Any) -> None:
        """Takes 2 validators and combines the validation"""
        self.validators = (validator_a, validator_b)
        super().__init__(*args, **kwargs)
        for attr in EQUALITY_ATTRS:
            if not getattr(self, attr, None):
                value = tuple((getattr(validator, attr) for validator in self.validators))
                setattr(self, attr, value)

    def validate(self, settings: Any, only: str | Sequence | None=None, exclude: str | Sequence | None=None, only_current_env: bool=False, variable_path: tuple | None=None) -> None:
        pass

    def __repr__(self):
        result = f'{self.__class__.__name__}('
        result += ', '.join((repr(v) for v in self.validators))
        result += ')'
        return result

class OrValidator(CombinedValidator):
    """Evaluates on Validator() | Validator()"""

    def validate(self, settings: Any, only: str | Sequence | None=None, exclude: str | Sequence | None=None, only_current_env: bool=False, variable_path: tuple | None=None) -> None:
        """Ensure at least one of the validators are valid"""
        pass

class AndValidator(CombinedValidator):
    """Evaluates on Validator() & Validator()"""

    def validate(self, settings: Any, only: str | Sequence | None=None, exclude: str | Sequence | None=None, only_current_env: bool=False, variable_path: tuple | None=None) -> None:
        """Ensure both the validators are valid"""
        pass

class ValidatorList(list):

    def __init__(self, settings: Settings, validators: Sequence[Validator] | None=None, *args: Validator, **kwargs: Any) -> None:
        if isinstance(validators, (list, tuple)):
            args = list(args) + list(validators)
        self._only = kwargs.pop('validate_only', None)
        self._exclude = kwargs.pop('validate_exclude', None)
        super().__init__(args, **kwargs)
        self.settings = settings

    def register(self, *args: Validator, **kwargs: Validator):
        pass

    def descriptions(self, flat: bool=False) -> dict[str, str | list[str]]:
        pass

    def validate(self, only: str | Sequence | None=None, exclude: str | Sequence | None=None, only_current_env: bool=False) -> None:
        pass

    def validate_all(self, only: str | Sequence | None=None, exclude: str | Sequence | None=None, only_current_env: bool=False, raise_error=True) -> list[ValidationError]:
        pass