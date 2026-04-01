from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
from functools import wraps
from typing import Any
from typing import Callable
from dynaconf.base import Settings
from dynaconf.loaders.base import SourceMetadata
__all__ = ['hookable', 'EMPTY_VALUE', 'Hook', 'EagerValue', 'HookValue', 'MethodValue', 'Action', 'HookableSettings', 'post_hook']

class Empty:
    ...
EMPTY_VALUE = Empty()

def hookable(function=None, name=None):
    """Adds before and after hooks to any method.

    :param function: function to be decorated
    :param name: name of the method to be decorated (default to method name)
    :return: decorated function

    Usage:

        class MyHookableClass(Settings):
            @hookable
            def execute_loaders(....):
                # do whatever you want here
                return super().execute_loaders(....)

        settings = Dynaconf(_wrapper_class=MyHookableClass)

        def hook_function(temp_settings, value, ...):
            # do whatever you want here
            return value

        settings.add_hook("after_execute_loaders", Hook(function))

        settings.FOO
        # will trigger execute_loaders
        # -> will trigger the hookable method
        # -> will execute registered hooks

    see tests/test_hooking.py for more examples.
    """
    pass

def get_hooks(obj):
    """get registered hooks from object
    must try different casing and accessors because of
    tests and casing mode set on dynaconf.
    """
    pass

@dataclass
class Hook:
    """Hook to wrap a callable on _registered_hooks list.

    :param callable: The callable to be wrapped

    The callable must accept the following arguments:

    - temp_settings: Settings or a Dict
    - value: The value to be processed wrapper in a HookValue
      (accumulated from previous hooks, last hook will receive the final value)
    - *args: The args passed to the original method
    - **kwargs: The kwargs passed to the original method

    The callable must return the value:

    - value: The processed value to be passed to the next hook
    """
    function: Callable

@dataclass
class HookValue:
    """Base class for hook values.
    Hooks must return a HookValue instance.
    """
    value: Any

    @classmethod
    def new(cls, value: Any) -> HookValue:
        """Return a new HookValue instance with the given value."""
        pass

    def __str__(self) -> str:
        return str(self.value)

    def __eq__(self, other) -> bool:
        return self.value == other

    def __ne__(self, other) -> bool:
        return self.value != other

    def __bool__(self) -> bool:
        return bool(self.value)

    def __len__(self) -> int:
        return len(self.value)

    def __iter__(self):
        return iter(self.value)

    def __getitem__(self, item):
        return self.value[item]

    def __setitem__(self, key, value):
        self.value[key] = value

    def __delitem__(self, key):
        del self.value[key]

    def __contains__(self, item):
        return item in self.value

    def __getattr__(self, item):
        return getattr(self.value, item)

    def __setattr__(self, key, value):
        if key == 'value':
            super().__setattr__(key, value)
        else:
            setattr(self.value, key, value)

    def __add__(self, other):
        return self.value + other

    def __sub__(self, other):
        return self.value - other

    def __mul__(self, other):
        return self.value * other

    def __truediv__(self, other):
        return self.value / other

    def __floordiv__(self, other):
        return self.value // other

    def __mod__(self, other):
        return self.value % other

    def __divmod__(self, other):
        return divmod(self.value, other)

    def __pow__(self, power, modulo=None):
        return pow(self.value, power, modulo)

    def __delattr__(self, item):
        delattr(self.value, item)

    def __repr__(self) -> str:
        return repr(self.value)

class MethodValue(HookValue):
    """A value returned by a method
    The main decorated method have its value wrapped in this class
    """

class EagerValue(HookValue):
    """Use this wrapper to return earlier from a hook.
    Main function is bypassed and value is passed to after hooks."""

class Action(str, Enum):
    """All the hookable functions"""
    AFTER_GET = 'after_get'
    BEFORE_GET = 'before_get'

class HookableSettings(Settings):
    """Wrapper for dynaconf.base.Settings that adds hooks to get method."""
    _REGISTERED_HOOKS: dict[Action, list[Hook]] = {}

    @hookable
    def get(self, *args, **kwargs):
        pass

class TempSettingsHolder:
    """Holds settings to be passed down to hooks.
    To save runtime resources initialize a copy of it only if accessed.
    """
    _temp_settings = None

    def __init__(self, settings):
        self._original_settings = settings

    @property
    def _settings(self):
        pass

    def __getattr__(self, attr):
        return getattr(self._settings, attr)

    def __getitem__(self, item):
        return self._settings[item]

    def __setitem__(self, item, value):
        self._settings[item] = value

    def __iter__(self):
        return iter(self._settings)

    def __contains__(self, item):
        return item in self._settings

    def __setattr__(self, attr, value):
        if attr in ['_original_settings', '_temp_settings']:
            super().__setattr__(attr, value)
        else:
            setattr(self._settings, attr, value)

def post_hook(function: Callable) -> Callable:
    """This decorator marks a function as a post hook.
    This works by adding the _dynaconf_hook attribute to the function,
    then the python loader, when reading the module, will look for
    this attribute and register the function as a post_hook for the settings.

    e.g: On a settings file with .py extension:

    from dynaconf import post_hook
    @post_hook
    def set_log_handlers(settings) -> dict:
        data = {}  # data to be merged into settings

        # conditionals
        if (logging := settings.get('LOGGING')) is not None:
            # do something with logging
            # add it back to data
            data['LOGGING'] = logging
        return data
    """
    pass