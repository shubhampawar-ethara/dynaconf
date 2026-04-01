from __future__ import print_function, absolute_import, division
from .error import *
from .nodes import *
from .compat import text_type, binary_type, to_unicode, PY2, PY3
from .compat import ordereddict
from .compat import nprint, nprintf
from .scalarstring import LiteralScalarString, FoldedScalarString, SingleQuotedScalarString, DoubleQuotedScalarString, PlainScalarString
from .scalarint import ScalarInt, BinaryInt, OctalInt, HexInt, HexCapsInt
from .scalarfloat import ScalarFloat
from .scalarbool import ScalarBoolean
from .timestamp import TimeStamp
import datetime
import sys
import types
if PY3:
    import copyreg
    import base64
else:
    import copy_reg as copyreg
if False:
    from typing import Dict, List, Any, Union, Text, Optional
__all__ = ['BaseRepresenter', 'SafeRepresenter', 'Representer', 'RepresenterError', 'RoundTripRepresenter']

class RepresenterError(YAMLError):
    pass
if PY2:

    def get_classobj_bases(cls):
        pass

class BaseRepresenter(object):
    yaml_representers = {}
    yaml_multi_representers = {}

    def __init__(self, default_style=None, default_flow_style=None, dumper=None):
        self.dumper = dumper
        if self.dumper is not None:
            self.dumper._representer = self
        self.default_style = default_style
        self.default_flow_style = default_flow_style
        self.represented_objects = {}
        self.object_keeper = []
        self.alias_key = None
        self.sort_base_mapping_type_on_output = True

    @property
    def serializer(self):
        pass

    def represent(self, data):
        pass

    def represent_data(self, data):
        pass

    def represent_key(self, data):
        """
        David Fraser: Extract a method to represent keys in mappings, so that
        a subclass can choose not to quote them (for example)
        used in represent_mapping
        https://bitbucket.org/davidfraser/pyyaml/commits/d81df6eb95f20cac4a79eed95ae553b5c6f77b8c
        """
        pass

    @classmethod
    def add_representer(cls, data_type, representer):
        pass

    @classmethod
    def add_multi_representer(cls, data_type, representer):
        pass

    def represent_scalar(self, tag, value, style=None, anchor=None):
        pass

    def represent_sequence(self, tag, sequence, flow_style=None):
        pass

    def represent_omap(self, tag, omap, flow_style=None):
        pass

    def represent_mapping(self, tag, mapping, flow_style=None):
        pass

    def ignore_aliases(self, data):
        pass

class SafeRepresenter(BaseRepresenter):

    def ignore_aliases(self, data):
        pass

    def represent_none(self, data):
        pass
    if PY3:

        def represent_str(self, data):
            pass

        def represent_binary(self, data):
            pass
    else:

        def represent_str(self, data):
            pass

        def represent_unicode(self, data):
            pass

    def represent_bool(self, data, anchor=None):
        pass

    def represent_int(self, data):
        pass
    if PY2:

        def represent_long(self, data):
            pass
    inf_value = 1e+300
    while repr(inf_value) != repr(inf_value * inf_value):
        inf_value *= inf_value

    def represent_float(self, data):
        pass

    def represent_list(self, data):
        pass

    def represent_dict(self, data):
        pass

    def represent_ordereddict(self, data):
        pass

    def represent_set(self, data):
        pass

    def represent_date(self, data):
        pass

    def represent_datetime(self, data):
        pass

    def represent_yaml_object(self, tag, data, cls, flow_style=None):
        pass

    def represent_undefined(self, data):
        pass
SafeRepresenter.add_representer(type(None), SafeRepresenter.represent_none)
SafeRepresenter.add_representer(str, SafeRepresenter.represent_str)
if PY2:
    SafeRepresenter.add_representer(unicode, SafeRepresenter.represent_unicode)
else:
    SafeRepresenter.add_representer(bytes, SafeRepresenter.represent_binary)
SafeRepresenter.add_representer(bool, SafeRepresenter.represent_bool)
SafeRepresenter.add_representer(int, SafeRepresenter.represent_int)
if PY2:
    SafeRepresenter.add_representer(long, SafeRepresenter.represent_long)
SafeRepresenter.add_representer(float, SafeRepresenter.represent_float)
SafeRepresenter.add_representer(list, SafeRepresenter.represent_list)
SafeRepresenter.add_representer(tuple, SafeRepresenter.represent_list)
SafeRepresenter.add_representer(dict, SafeRepresenter.represent_dict)
SafeRepresenter.add_representer(set, SafeRepresenter.represent_set)
SafeRepresenter.add_representer(ordereddict, SafeRepresenter.represent_ordereddict)
if sys.version_info >= (2, 7):
    import collections
    SafeRepresenter.add_representer(collections.OrderedDict, SafeRepresenter.represent_ordereddict)
SafeRepresenter.add_representer(datetime.date, SafeRepresenter.represent_date)
SafeRepresenter.add_representer(datetime.datetime, SafeRepresenter.represent_datetime)
SafeRepresenter.add_representer(None, SafeRepresenter.represent_undefined)

class Representer(SafeRepresenter):
    if PY2:

        def represent_str(self, data):
            pass

        def represent_unicode(self, data):
            pass

        def represent_long(self, data):
            pass

    def represent_complex(self, data):
        pass

    def represent_tuple(self, data):
        pass

    def represent_name(self, data):
        pass

    def represent_module(self, data):
        pass
    if PY2:

        def represent_instance(self, data):
            pass

    def represent_object(self, data):
        pass
if PY2:
    Representer.add_representer(str, Representer.represent_str)
    Representer.add_representer(unicode, Representer.represent_unicode)
    Representer.add_representer(long, Representer.represent_long)
Representer.add_representer(complex, Representer.represent_complex)
Representer.add_representer(tuple, Representer.represent_tuple)
Representer.add_representer(type, Representer.represent_name)
if PY2:
    Representer.add_representer(types.ClassType, Representer.represent_name)
Representer.add_representer(types.FunctionType, Representer.represent_name)
Representer.add_representer(types.BuiltinFunctionType, Representer.represent_name)
Representer.add_representer(types.ModuleType, Representer.represent_module)
if PY2:
    Representer.add_multi_representer(types.InstanceType, Representer.represent_instance)
Representer.add_multi_representer(object, Representer.represent_object)
Representer.add_multi_representer(type, Representer.represent_name)
from .comments import CommentedMap, CommentedOrderedMap, CommentedSeq, CommentedKeySeq, CommentedKeyMap, CommentedSet, comment_attrib, merge_attrib, TaggedScalar

class RoundTripRepresenter(SafeRepresenter):

    def __init__(self, default_style=None, default_flow_style=None, dumper=None):
        if not hasattr(dumper, 'typ') and default_flow_style is None:
            default_flow_style = False
        SafeRepresenter.__init__(self, default_style=default_style, default_flow_style=default_flow_style, dumper=dumper)

    def ignore_aliases(self, data):
        pass

    def represent_none(self, data):
        pass

    def represent_literal_scalarstring(self, data):
        pass
    represent_preserved_scalarstring = represent_literal_scalarstring

    def represent_folded_scalarstring(self, data):
        pass

    def represent_single_quoted_scalarstring(self, data):
        pass

    def represent_double_quoted_scalarstring(self, data):
        pass

    def represent_plain_scalarstring(self, data):
        pass

    def insert_underscore(self, prefix, s, underscore, anchor=None):
        pass

    def represent_scalar_int(self, data):
        pass

    def represent_binary_int(self, data):
        pass

    def represent_octal_int(self, data):
        pass

    def represent_hex_int(self, data):
        pass

    def represent_hex_caps_int(self, data):
        pass

    def represent_scalar_float(self, data):
        """ this is way more complicated """
        pass

    def represent_sequence(self, tag, sequence, flow_style=None):
        pass

    def merge_comments(self, node, comments):
        pass

    def represent_key(self, data):
        pass

    def represent_mapping(self, tag, mapping, flow_style=None):
        pass

    def represent_omap(self, tag, omap, flow_style=None):
        pass

    def represent_set(self, setting):
        pass

    def represent_dict(self, data):
        """write out tag if saved on loading"""
        pass

    def represent_list(self, data):
        pass

    def represent_datetime(self, data):
        pass

    def represent_tagged_scalar(self, data):
        pass

    def represent_scalar_bool(self, data):
        pass
RoundTripRepresenter.add_representer(type(None), RoundTripRepresenter.represent_none)
RoundTripRepresenter.add_representer(LiteralScalarString, RoundTripRepresenter.represent_literal_scalarstring)
RoundTripRepresenter.add_representer(FoldedScalarString, RoundTripRepresenter.represent_folded_scalarstring)
RoundTripRepresenter.add_representer(SingleQuotedScalarString, RoundTripRepresenter.represent_single_quoted_scalarstring)
RoundTripRepresenter.add_representer(DoubleQuotedScalarString, RoundTripRepresenter.represent_double_quoted_scalarstring)
RoundTripRepresenter.add_representer(PlainScalarString, RoundTripRepresenter.represent_plain_scalarstring)
RoundTripRepresenter.add_representer(ScalarInt, RoundTripRepresenter.represent_scalar_int)
RoundTripRepresenter.add_representer(BinaryInt, RoundTripRepresenter.represent_binary_int)
RoundTripRepresenter.add_representer(OctalInt, RoundTripRepresenter.represent_octal_int)
RoundTripRepresenter.add_representer(HexInt, RoundTripRepresenter.represent_hex_int)
RoundTripRepresenter.add_representer(HexCapsInt, RoundTripRepresenter.represent_hex_caps_int)
RoundTripRepresenter.add_representer(ScalarFloat, RoundTripRepresenter.represent_scalar_float)
RoundTripRepresenter.add_representer(ScalarBoolean, RoundTripRepresenter.represent_scalar_bool)
RoundTripRepresenter.add_representer(CommentedSeq, RoundTripRepresenter.represent_list)
RoundTripRepresenter.add_representer(CommentedMap, RoundTripRepresenter.represent_dict)
RoundTripRepresenter.add_representer(CommentedOrderedMap, RoundTripRepresenter.represent_ordereddict)
if sys.version_info >= (2, 7):
    import collections
    RoundTripRepresenter.add_representer(collections.OrderedDict, RoundTripRepresenter.represent_ordereddict)
RoundTripRepresenter.add_representer(CommentedSet, RoundTripRepresenter.represent_set)
RoundTripRepresenter.add_representer(TaggedScalar, RoundTripRepresenter.represent_tagged_scalar)
RoundTripRepresenter.add_representer(TimeStamp, RoundTripRepresenter.represent_datetime)