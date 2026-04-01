from __future__ import print_function, absolute_import, division
import datetime
import base64
import binascii
import re
import sys
import types
import warnings
from .error import MarkedYAMLError, MarkedYAMLFutureWarning, MantissaNoDotYAML1_1Warning
from .nodes import *
from .nodes import SequenceNode, MappingNode, ScalarNode
from .compat import utf8, builtins_module, to_str, PY2, PY3, text_type, nprint, nprintf, version_tnf
from .compat import ordereddict, Hashable, MutableSequence
from .compat import MutableMapping
from .comments import *
from .comments import CommentedMap, CommentedOrderedMap, CommentedSet, CommentedKeySeq, CommentedSeq, TaggedScalar, CommentedKeyMap
from .scalarstring import SingleQuotedScalarString, DoubleQuotedScalarString, LiteralScalarString, FoldedScalarString, PlainScalarString, ScalarString
from .scalarint import ScalarInt, BinaryInt, OctalInt, HexInt, HexCapsInt
from .scalarfloat import ScalarFloat
from .scalarbool import ScalarBoolean
from .timestamp import TimeStamp
from .util import RegExp
if False:
    from typing import Any, Dict, List, Set, Generator, Union, Optional
__all__ = ['BaseConstructor', 'SafeConstructor', 'Constructor', 'ConstructorError', 'RoundTripConstructor']

class ConstructorError(MarkedYAMLError):
    pass

class DuplicateKeyFutureWarning(MarkedYAMLFutureWarning):
    pass

class DuplicateKeyError(MarkedYAMLFutureWarning):
    pass

class BaseConstructor(object):
    yaml_constructors = {}
    yaml_multi_constructors = {}

    def __init__(self, preserve_quotes=None, loader=None):
        self.loader = loader
        if self.loader is not None and getattr(self.loader, '_constructor', None) is None:
            self.loader._constructor = self
        self.loader = loader
        self.yaml_base_dict_type = dict
        self.yaml_base_list_type = list
        self.constructed_objects = {}
        self.recursive_objects = {}
        self.state_generators = []
        self.deep_construct = False
        self._preserve_quotes = preserve_quotes
        self.allow_duplicate_keys = version_tnf((0, 15, 1), (0, 16))

    @property
    def composer(self):
        pass

    @property
    def resolver(self):
        pass

    def check_data(self):
        pass

    def get_data(self):
        pass

    def get_single_data(self):
        pass

    def construct_document(self, node):
        pass

    def construct_object(self, node, deep=False):
        """deep is True when creating an object/mapping recursively,
        in that case want the underlying elements available during construction
        """
        pass

    def construct_non_recursive_object(self, node, tag=None):
        pass

    def construct_scalar(self, node):
        pass

    def construct_sequence(self, node, deep=False):
        """deep is True when creating an object/mapping recursively,
        in that case want the underlying elements available during construction
        """
        pass

    def construct_mapping(self, node, deep=False):
        """deep is True when creating an object/mapping recursively,
        in that case want the underlying elements available during construction
        """
        pass

    def check_mapping_key(self, node, key_node, mapping, key, value):
        """return True if key is unique"""
        pass

    def check_set_key(self, node, key_node, setting, key):
        pass

    def construct_pairs(self, node, deep=False):
        pass

    @classmethod
    def add_constructor(cls, tag, constructor):
        pass

    @classmethod
    def add_multi_constructor(cls, tag_prefix, multi_constructor):
        pass

class SafeConstructor(BaseConstructor):

    def construct_scalar(self, node):
        pass

    def flatten_mapping(self, node):
        """
        This implements the merge key feature http://yaml.org/type/merge.html
        by inserting keys from the merge dict/list of dicts if not yet
        available in this node
        """
        pass

    def construct_mapping(self, node, deep=False):
        """deep is True when creating an object/mapping recursively,
        in that case want the underlying elements available during construction
        """
        pass

    def construct_yaml_null(self, node):
        pass
    bool_values = {u'yes': True, u'no': False, u'y': True, u'n': False, u'true': True, u'false': False, u'on': True, u'off': False}

    def construct_yaml_bool(self, node):
        pass

    def construct_yaml_int(self, node):
        pass
    inf_value = 1e+300
    while inf_value != inf_value * inf_value:
        inf_value *= inf_value
    nan_value = -inf_value / inf_value

    def construct_yaml_float(self, node):
        pass
    if PY3:

        def construct_yaml_binary(self, node):
            pass
    else:

        def construct_yaml_binary(self, node):
            pass
    timestamp_regexp = RegExp(u'^(?P<year>[0-9][0-9][0-9][0-9])\n          -(?P<month>[0-9][0-9]?)\n          -(?P<day>[0-9][0-9]?)\n          (?:((?P<t>[Tt])|[ \\t]+)   # explictly not retaining extra spaces\n          (?P<hour>[0-9][0-9]?)\n          :(?P<minute>[0-9][0-9])\n          :(?P<second>[0-9][0-9])\n          (?:\\.(?P<fraction>[0-9]*))?\n          (?:[ \\t]*(?P<tz>Z|(?P<tz_sign>[-+])(?P<tz_hour>[0-9][0-9]?)\n          (?::(?P<tz_minute>[0-9][0-9]))?))?)?$', re.X)

    def construct_yaml_timestamp(self, node, values=None):
        pass

    def construct_yaml_omap(self, node):
        pass

    def construct_yaml_pairs(self, node):
        pass

    def construct_yaml_set(self, node):
        pass

    def construct_yaml_str(self, node):
        pass

    def construct_yaml_seq(self, node):
        pass

    def construct_yaml_map(self, node):
        pass

    def construct_yaml_object(self, node, cls):
        pass

    def construct_undefined(self, node):
        pass
SafeConstructor.add_constructor(u'tag:yaml.org,2002:null', SafeConstructor.construct_yaml_null)
SafeConstructor.add_constructor(u'tag:yaml.org,2002:bool', SafeConstructor.construct_yaml_bool)
SafeConstructor.add_constructor(u'tag:yaml.org,2002:int', SafeConstructor.construct_yaml_int)
SafeConstructor.add_constructor(u'tag:yaml.org,2002:float', SafeConstructor.construct_yaml_float)
SafeConstructor.add_constructor(u'tag:yaml.org,2002:binary', SafeConstructor.construct_yaml_binary)
SafeConstructor.add_constructor(u'tag:yaml.org,2002:timestamp', SafeConstructor.construct_yaml_timestamp)
SafeConstructor.add_constructor(u'tag:yaml.org,2002:omap', SafeConstructor.construct_yaml_omap)
SafeConstructor.add_constructor(u'tag:yaml.org,2002:pairs', SafeConstructor.construct_yaml_pairs)
SafeConstructor.add_constructor(u'tag:yaml.org,2002:set', SafeConstructor.construct_yaml_set)
SafeConstructor.add_constructor(u'tag:yaml.org,2002:str', SafeConstructor.construct_yaml_str)
SafeConstructor.add_constructor(u'tag:yaml.org,2002:seq', SafeConstructor.construct_yaml_seq)
SafeConstructor.add_constructor(u'tag:yaml.org,2002:map', SafeConstructor.construct_yaml_map)
SafeConstructor.add_constructor(None, SafeConstructor.construct_undefined)
if PY2:

    class classobj:
        pass

class Constructor(SafeConstructor):

    def construct_python_str(self, node):
        pass

    def construct_python_unicode(self, node):
        pass
    if PY3:

        def construct_python_bytes(self, node):
            pass

    def construct_python_long(self, node):
        pass

    def construct_python_complex(self, node):
        pass

    def construct_python_tuple(self, node):
        pass

    def find_python_module(self, name, mark):
        pass

    def find_python_name(self, name, mark):
        pass

    def construct_python_name(self, suffix, node):
        pass

    def construct_python_module(self, suffix, node):
        pass

    def make_python_instance(self, suffix, node, args=None, kwds=None, newobj=False):
        pass

    def set_python_instance_state(self, instance, state):
        pass

    def construct_python_object(self, suffix, node):
        pass

    def construct_python_object_apply(self, suffix, node, newobj=False):
        pass

    def construct_python_object_new(self, suffix, node):
        pass
Constructor.add_constructor(u'tag:yaml.org,2002:python/none', Constructor.construct_yaml_null)
Constructor.add_constructor(u'tag:yaml.org,2002:python/bool', Constructor.construct_yaml_bool)
Constructor.add_constructor(u'tag:yaml.org,2002:python/str', Constructor.construct_python_str)
Constructor.add_constructor(u'tag:yaml.org,2002:python/unicode', Constructor.construct_python_unicode)
if PY3:
    Constructor.add_constructor(u'tag:yaml.org,2002:python/bytes', Constructor.construct_python_bytes)
Constructor.add_constructor(u'tag:yaml.org,2002:python/int', Constructor.construct_yaml_int)
Constructor.add_constructor(u'tag:yaml.org,2002:python/long', Constructor.construct_python_long)
Constructor.add_constructor(u'tag:yaml.org,2002:python/float', Constructor.construct_yaml_float)
Constructor.add_constructor(u'tag:yaml.org,2002:python/complex', Constructor.construct_python_complex)
Constructor.add_constructor(u'tag:yaml.org,2002:python/list', Constructor.construct_yaml_seq)
Constructor.add_constructor(u'tag:yaml.org,2002:python/tuple', Constructor.construct_python_tuple)
Constructor.add_constructor(u'tag:yaml.org,2002:python/dict', Constructor.construct_yaml_map)
Constructor.add_multi_constructor(u'tag:yaml.org,2002:python/name:', Constructor.construct_python_name)
Constructor.add_multi_constructor(u'tag:yaml.org,2002:python/module:', Constructor.construct_python_module)
Constructor.add_multi_constructor(u'tag:yaml.org,2002:python/object:', Constructor.construct_python_object)
Constructor.add_multi_constructor(u'tag:yaml.org,2002:python/object/apply:', Constructor.construct_python_object_apply)
Constructor.add_multi_constructor(u'tag:yaml.org,2002:python/object/new:', Constructor.construct_python_object_new)

class RoundTripConstructor(SafeConstructor):
    """need to store the comments on the node itself,
    as well as on the items
    """

    def construct_scalar(self, node):
        pass

    def construct_yaml_int(self, node):
        pass

    def construct_yaml_float(self, node):
        pass

    def construct_yaml_str(self, node):
        pass

    def construct_rt_sequence(self, node, seqtyp, deep=False):
        pass

    def flatten_mapping(self, node):
        """
        This implements the merge key feature http://yaml.org/type/merge.html
        by inserting keys from the merge dict/list of dicts if not yet
        available in this node
        """
        pass

    def _sentinel(self):
        pass

    def construct_mapping(self, node, maptyp, deep=False):
        pass

    def construct_setting(self, node, typ, deep=False):
        pass

    def construct_yaml_seq(self, node):
        pass

    def construct_yaml_map(self, node):
        pass

    def set_collection_style(self, data, node):
        pass

    def construct_yaml_object(self, node, cls):
        pass

    def construct_yaml_omap(self, node):
        pass

    def construct_yaml_set(self, node):
        pass

    def construct_undefined(self, node):
        pass

    def construct_yaml_timestamp(self, node, values=None):
        pass

    def construct_yaml_bool(self, node):
        pass
RoundTripConstructor.add_constructor(u'tag:yaml.org,2002:null', RoundTripConstructor.construct_yaml_null)
RoundTripConstructor.add_constructor(u'tag:yaml.org,2002:bool', RoundTripConstructor.construct_yaml_bool)
RoundTripConstructor.add_constructor(u'tag:yaml.org,2002:int', RoundTripConstructor.construct_yaml_int)
RoundTripConstructor.add_constructor(u'tag:yaml.org,2002:float', RoundTripConstructor.construct_yaml_float)
RoundTripConstructor.add_constructor(u'tag:yaml.org,2002:binary', RoundTripConstructor.construct_yaml_binary)
RoundTripConstructor.add_constructor(u'tag:yaml.org,2002:timestamp', RoundTripConstructor.construct_yaml_timestamp)
RoundTripConstructor.add_constructor(u'tag:yaml.org,2002:omap', RoundTripConstructor.construct_yaml_omap)
RoundTripConstructor.add_constructor(u'tag:yaml.org,2002:pairs', RoundTripConstructor.construct_yaml_pairs)
RoundTripConstructor.add_constructor(u'tag:yaml.org,2002:set', RoundTripConstructor.construct_yaml_set)
RoundTripConstructor.add_constructor(u'tag:yaml.org,2002:str', RoundTripConstructor.construct_yaml_str)
RoundTripConstructor.add_constructor(u'tag:yaml.org,2002:seq', RoundTripConstructor.construct_yaml_seq)
RoundTripConstructor.add_constructor(u'tag:yaml.org,2002:map', RoundTripConstructor.construct_yaml_map)
RoundTripConstructor.add_constructor(None, RoundTripConstructor.construct_undefined)