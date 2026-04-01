from __future__ import annotations
import json
import os
import re
import string
import warnings
from contextlib import suppress
from functools import wraps
from dynaconf.nodes import DataDict
from dynaconf.nodes import recursively_evaluate_lazy_format
from dynaconf.utils import extract_json_objects
from dynaconf.utils import isnamedtupleinstance
from dynaconf.utils import multi_replace
from dynaconf.utils.functional import empty
from dynaconf.vendor import toml
from dynaconf.vendor import tomllib
try:
    import jinja2
    from jinja2.sandbox import SandboxedEnvironment
    jinja_env = SandboxedEnvironment()
    for p_method in ('abspath', 'realpath', 'relpath', 'dirname', 'basename'):
        jinja_env.filters[p_method] = getattr(os.path, p_method)
except ImportError:
    jinja_env = None
true_values = ('t', 'true', 'enabled', '1', 'on', 'yes')
false_values = ('f', 'false', 'disabled', '0', 'off', 'no', '')
KV_PATTERN = re.compile('([a-zA-Z0-9_.  ]*=[a-zA-Z0-9_.\\-:/@]*)')
"matches `a=b, c=d, e=f` used on `VALUE='@merge foo=bar'` variables."
KV_PATTERN_QUOTED = re.compile('([a-zA-Z0-9_.]+)\\s*=\\s*(?:"([^"]*)"|\'([^\']*)\'|([a-zA-Z0-9_.\\-:/@]*))')
'\nMatches key=value pairs with optional quoted values.\nSupports: key=value, key="value with spaces", key=\'value with, comma\'\nCaptures: (key, double_quoted_val, single_quoted_val, unquoted_val)\n'

class DynaconfFormatError(Exception):
    """Error to raise when formatting a lazy variable fails"""

class DynaconfParseError(Exception):
    """Error to raise when parsing @casts"""

class DynaconfFileNotFoundError(FileNotFoundError):
    """Error to raise when a file is not found"""

def _parse_quoted_string(value: str) -> tuple[str, str]:
    """
    Parse a string that may contain quoted values.

    Returns (unquoted_value, remainder)

    Examples:
        '"quoted value" rest' -> ("quoted value", "rest")
        "'quoted' rest" -> ("quoted", "rest")
        'unquoted rest' -> ("unquoted", "rest")
    """
    pass

class MetaValue:
    """A Marker to trigger specific actions on `set` and `object_merge`"""
    _meta_value = True

    def __init__(self, value, box_settings):
        self.box_settings = box_settings
        self.value = parse_conf_data(value, tomlfy=True, box_settings=box_settings)

    def __repr__(self):
        return f'{self.__class__.__name__}({self.value}) on {id(self)}'

    def unwrap(self):
        pass

class Reset(MetaValue):
    """Triggers an existing key to be reset to its value
    NOTE: DEPRECATED on v3.0.0
    """
    _dynaconf_reset = True

    def __init__(self, value, box_settings):
        self.box_settings = box_settings
        self.value = parse_conf_data(value, tomlfy=True, box_settings=self.box_settings)
        warnings.warn(f'{self.value} does not need `@reset` anymore.')

class Del(MetaValue):
    """Triggers an existing key to be deleted"""
    _dynaconf_del = True

    def unwrap(self):
        pass

class Merge(MetaValue):
    """Triggers an existing key to be merged"""
    _dynaconf_merge = True

    def __init__(self, value, box_settings, unique=False):
        if unique:
            self._dynaconf_merge_unique = True
        self.box_settings = box_settings
        self.value = parse_conf_data(value, tomlfy=True, box_settings=box_settings)
        if isinstance(self.value, (int, float, bool)):
            self.value = [self.value]
        elif isinstance(self.value, str):
            json_object = list(extract_json_objects(multi_replace(self.value, {': True': ': true', ':True': ': true', ': False': ': false', ':False': ': false', ': None': ': null', ':None': ': null'})))
            if len(json_object) == 1:
                self.value = json_object[0]
            else:
                matches = KV_PATTERN_QUOTED.findall(self.value)
                if matches:
                    self.value = {}
                    for match in matches:
                        key = match[0].strip()
                        value = match[1] or match[2] or match[3]
                        self.value[key] = parse_conf_data(value, tomlfy=True, box_settings=box_settings)
                else:
                    matches = KV_PATTERN.findall(self.value)
                    if matches:
                        self.value = {k.strip(): parse_conf_data(v, tomlfy=True, box_settings=box_settings) for k, v in (match.strip().split('=') for match in matches)}
                    elif ',' in self.value:
                        self.value = [parse_conf_data(v, tomlfy=True, box_settings=box_settings) for v in self.value.split(',')]
                    else:
                        self.value = [self.value]
        self.unique = unique

class Insert(MetaValue):
    """Triggers the value to be inserted into a list at specific index"""
    _dynaconf_insert = True

    def __init__(self, value, box_settings):
        """
        Parse value which can be in formats:
        - `0 foo` or `-1 foo` - index and value
        - `0 "foo bar"` - index and quoted multi-word value
        - `foo` - value only (index defaults to 0)
        - `"foo bar"` - quoted value only (index defaults to 0)
        - `42 foo` - number as index with value
        - `42` - just a value (treated as value, not index)

        Supports quoted values with single or double quotes for multi-word values.

        Examples:
            -1 foo -> index = -1, value = "foo"
            0 "foo bar" -> index = 0, value = "foo bar"
            'hello world' -> index = 0, value = "hello world"
            42 "value" -> index = 42, value = "value"
            @json {"key": "value"} -> index = 0, value = {"key": "value"}
        """
        self.box_settings = box_settings
        first_token, remainder = _parse_quoted_string(value)
        try:
            if first_token and first_token.lstrip('-+')[0].isdigit():
                index = int(first_token)
                if remainder:
                    if remainder and remainder[0] in ('"', "'"):
                        parsed_value, _ = _parse_quoted_string(remainder)
                    else:
                        parsed_value = remainder
                else:
                    index = 0
                    parsed_value = first_token
            else:
                if remainder:
                    parsed_value = value
                else:
                    parsed_value = first_token
                index = 0
        except (ValueError, IndexError):
            index = 0
            parsed_value = value
        self.index = index
        self.value = parse_conf_data(parsed_value, tomlfy=True, box_settings=box_settings)

class BaseFormatter:

    def __init__(self, function, token):
        self.function = function
        self.token = token

    def __call__(self, value, **context):
        try:
            return self.function(value, **context)
        except (KeyError, AttributeError) as exc:
            raise DynaconfFormatError(f"Dynaconf can't interpolate variable because {exc}") from exc

    def __str__(self):
        return str(self.token)

def _jinja_formatter(value: str, **context) -> str:
    pass

def _get_formatter(value, **context):
    """
    Invokes settings.get from the annotation in value.

    value can be one of the following:

    @get KEY
    @get KEY @int
    @get KEY default_value
    @get KEY @int default_value
    @get KEY "default value"
    @get KEY @int "default value"
    @get KEY "default value" @int

    @marker KEY_TO_LOOKUP @OPTIONAL_CAST OPTIONAL_DEFAULT_VALUE

    key group will match the key
    cast group will match anything provided after @
    the default group will match single-word or quoted multi-word values
    """
    pass

def _read_file_formatter(value, **context):
    """Reads a file and returns its content.
    takes a file path, reads the content and returns it.

    @read_file /abspath/path/to/file
    @read_file relative/path/to/file
    @read_file file
    @read_file file default_value
    @read_file "/path/with spaces/file.txt"
    @read_file "/path/file.txt" default_value

    @marker FILEPATH OPTIONAL_DEFAULT_VALUE

    The path can be absolute or relative to the current working directory,
    default_value can be set to return if the file does not exist.
    Paths with spaces must be quoted (single or double quotes).
    Raises error if file cannot be read.
    Sets empty string if file is empty.
    Only UTF-8 encoded text files are supported.

    Can be composed with @get, @jinja and @format

    @read_file @jinja /path/to/{{this.FILENAME}}
    @read_file @format /path/to/{this.FILENAME}
    @read_file @get FILENAME
    """
    pass

class SafeFormatter(string.Formatter):

    def get_field(self, field_name, args, context):
        pass

    def _validate_key_exists(self, field_name: str, context):
        pass

def _format_formatter(input: str, **context) -> str:
    pass

class Formatters:
    """Dynaconf builtin formatters"""
    python_formatter = BaseFormatter(_format_formatter, 'format')
    jinja_formatter = BaseFormatter(_jinja_formatter, 'jinja')
    get_formatter = BaseFormatter(_get_formatter, 'get')
    read_file_formatter = BaseFormatter(_read_file_formatter, 'read_file')

class Lazy:
    """Holds data to format lazily."""
    _dynaconf_lazy_format = True

    def __init__(self, value=empty, formatter=Formatters.python_formatter, casting=None):
        self.value = value
        self.casting = casting
        if isinstance(formatter, BaseFormatter):
            self.formatter = formatter
        else:
            self.formatter = BaseFormatter(formatter, 'lambda')

    @property
    def context(self):
        """Builds a context for formatting."""
        pass

    def __call__(self, settings, validator_object=None):
        """LazyValue triggers format lazily."""
        self.settings = settings
        self.context['_validator_object'] = validator_object
        result = self.formatter(self.value, **self.context)
        if self.casting is not None:
            result = self.casting(result)
        return result

    def __str__(self):
        """Gives string representation for the object."""
        return str(self.value)

    def __repr__(self):
        """Give the quoted str representation"""
        return f"'@{self.formatter} {self.value}'"

    def _dynaconf_encode(self):
        """Encodes this object values to be serializable to json"""
        pass

    def set_casting(self, casting):
        """Set the casting and return the instance."""
        pass

def try_to_encode(value, callback=str):
    """Tries to encode a value by verifying existence of `_dynaconf_encode`"""
    pass

def evaluate_lazy_format(f):
    """Marks a method on Settings instance to
    lazily evaluate LazyFormat objects upon access."""
    pass

def _safe_int_casting(value):
    """Safely cast to int with better error messages."""
    pass

def _safe_float_casting(value):
    """Safely cast to float with better error messages."""
    pass

def lazy_casting(value, cast_func):
    """Helper function to handle Lazy casting."""
    pass

def _safe_json_parse(value):
    """Safely parse JSON, handling single quotes and Python dict syntax.

    Tries in order:
    1. Standard JSON (double quotes)
    2. Extract JSON from string with boolean/None fixes
    3. Python literal syntax (ast.literal_eval)

    This handles cases like:
    - {'key': 'value'} (Python dict syntax)
    - {"key": "It's working"} (apostrophes in values)
    - {'message': "Hello, World!"} (mixed quotes)
    """
    pass

def json_casting(value):
    """Helper function to handle JSON casting."""
    pass

def bool_casting(value):
    """Helper function to handle boolean casting."""
    pass

def string_casting(value, str_func):
    """Helper function to handle string transformations."""
    pass
converters = {'@str': lambda value: lazy_casting(value, str), '@int': lambda value: lazy_casting(value, _safe_int_casting), '@float': lambda value: lazy_casting(value, _safe_float_casting), '@bool': bool_casting, '@json': json_casting, '@format': lambda value: Lazy(value), '@jinja': lambda value: Lazy(value, formatter=Formatters.jinja_formatter), '@reset': Reset, '@del': Del, '@merge': Merge, '@merge_unique': lambda value, box_settings: Merge(value, box_settings, unique=True), '@insert': Insert, '@get': lambda value: Lazy(value, formatter=Formatters.get_formatter), '@read_file': lambda value: Lazy(value, formatter=Formatters.read_file_formatter), '@upper': lambda value: string_casting(value, str.upper), '@lower': lambda value: string_casting(value, str.lower), '@title': lambda value: string_casting(value, str.title), '@capitalize': lambda value: string_casting(value, str.capitalize), '@strip': lambda value: string_casting(value, str.strip), '@lstrip': lambda value: string_casting(value, str.lstrip), '@rstrip': lambda value: string_casting(value, str.rstrip), '@split': lambda value: string_casting(value, str.split), '@casefold': lambda value: string_casting(value, str.casefold), '@swapcase': lambda value: string_casting(value, str.swapcase), '@note': lambda value: None, '@comment': lambda value: None, '@null': lambda value: None, '@none': lambda value: None, '@empty': lambda value: empty}

def apply_converter(converter_key, value, box_settings):
    """
    Get converter and apply it to @value.

    Lazy converters will return Lazy objects for later evaluation.
    """
    pass

def add_converter(converter_key, func):
    """Adds a new converter to the converters dict"""
    pass

def parse_with_toml(data):
    """Uses TOML syntax to parse data"""
    pass

def _parse_conf_data(data, tomlfy=False, box_settings=None):
    """
    @int @bool @float @json (for lists and dicts)
    strings does not need converters

    export DYNACONF_DEFAULT_THEME='material'
    export DYNACONF_DEBUG='@bool True'
    export DYNACONF_DEBUG_TOOLBAR_ENABLED='@bool False'
    export DYNACONF_PAGINATION_PER_PAGE='@int 20'
    export DYNACONF_MONGODB_SETTINGS='@json {"DB": "quokka_db"}'
    export DYNACONF_ALLOWED_EXTENSIONS='@json ["jpg", "png"]'
    """
    pass

def parse_conf_data(data, tomlfy=False, box_settings=None, tomlfy_filter=None):
    """
    Apply parsing tokens recursively and return transformed data.

    Strings with lazy parser (e.g, @format) will become Lazy objects.
    """
    pass

def unparse_conf_data(value):
    pass

def boolean_fix(value: str | None):
    """Gets a value like `True/False` and turns to `true/false`
    This function exists because of issue #976
    Toml parser casts booleans from true/false lower case
    however envvars are usually exported as True/False capitalized
    by mistake, this helper fixes it for envvars only.

    Assume envvars are always str.
    """
    pass