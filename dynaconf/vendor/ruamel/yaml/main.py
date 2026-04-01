from __future__ import absolute_import, unicode_literals, print_function
import sys
import os
import warnings
import glob
from importlib import import_module
import dynaconf.vendor.ruamel as ruamel
from .error import UnsafeLoaderWarning, YAMLError
from .tokens import *
from .events import *
from .nodes import *
from .loader import BaseLoader, SafeLoader, Loader, RoundTripLoader
from .dumper import BaseDumper, SafeDumper, Dumper, RoundTripDumper
from .compat import StringIO, BytesIO, with_metaclass, PY3, nprint
from .resolver import VersionedResolver, Resolver
from .representer import BaseRepresenter, SafeRepresenter, Representer, RoundTripRepresenter
from .constructor import BaseConstructor, SafeConstructor, Constructor, RoundTripConstructor
from .loader import Loader as UnsafeLoader
if False:
    from typing import List, Set, Dict, Union, Any, Callable, Optional, Text
    from .compat import StreamType, StreamTextType, VersionType
    if PY3:
        from pathlib import Path
    else:
        Path = Any
try:
    from _ruamel_yaml import CParser, CEmitter
except:
    CParser = CEmitter = None
enforce = object()

class YAML(object):

    def __init__(self, _kw=enforce, typ=None, pure=False, output=None, plug_ins=None):
        """
        _kw: not used, forces keyword arguments in 2.7 (in 3 you can do (*, safe_load=..)
        typ: 'rt'/None -> RoundTripLoader/RoundTripDumper,  (default)
             'safe'    -> SafeLoader/SafeDumper,
             'unsafe'  -> normal/unsafe Loader/Dumper
             'base'    -> baseloader
        pure: if True only use Python modules
        input/output: needed to work as context manager
        plug_ins: a list of plug-in files
        """
        if _kw is not enforce:
            raise TypeError('{}.__init__() takes no positional argument but at least one was given ({!r})'.format(self.__class__.__name__, _kw))
        self.typ = ['rt'] if typ is None else typ if isinstance(typ, list) else [typ]
        self.pure = pure
        self._output = output
        self._context_manager = None
        self.plug_ins = []
        for pu in ([] if plug_ins is None else plug_ins) + self.official_plug_ins():
            file_name = pu.replace(os.sep, '.')
            self.plug_ins.append(import_module(file_name))
        self.Resolver = ruamel.yaml.resolver.VersionedResolver
        self.allow_unicode = True
        self.Reader = None
        self.Representer = None
        self.Constructor = None
        self.Scanner = None
        self.Serializer = None
        self.default_flow_style = None
        typ_found = 1
        setup_rt = False
        if 'rt' in self.typ:
            setup_rt = True
        elif 'safe' in self.typ:
            self.Emitter = ruamel.yaml.emitter.Emitter if pure or CEmitter is None else CEmitter
            self.Representer = ruamel.yaml.representer.SafeRepresenter
            self.Parser = ruamel.yaml.parser.Parser if pure or CParser is None else CParser
            self.Composer = ruamel.yaml.composer.Composer
            self.Constructor = ruamel.yaml.constructor.SafeConstructor
        elif 'base' in self.typ:
            self.Emitter = ruamel.yaml.emitter.Emitter
            self.Representer = ruamel.yaml.representer.BaseRepresenter
            self.Parser = ruamel.yaml.parser.Parser if pure or CParser is None else CParser
            self.Composer = ruamel.yaml.composer.Composer
            self.Constructor = ruamel.yaml.constructor.BaseConstructor
        elif 'unsafe' in self.typ:
            self.Emitter = ruamel.yaml.emitter.Emitter if pure or CEmitter is None else CEmitter
            self.Representer = ruamel.yaml.representer.Representer
            self.Parser = ruamel.yaml.parser.Parser if pure or CParser is None else CParser
            self.Composer = ruamel.yaml.composer.Composer
            self.Constructor = ruamel.yaml.constructor.Constructor
        else:
            setup_rt = True
            typ_found = 0
        if setup_rt:
            self.default_flow_style = False
            self.Emitter = ruamel.yaml.emitter.Emitter
            self.Serializer = ruamel.yaml.serializer.Serializer
            self.Representer = ruamel.yaml.representer.RoundTripRepresenter
            self.Scanner = ruamel.yaml.scanner.RoundTripScanner
            self.Parser = ruamel.yaml.parser.RoundTripParser
            self.Composer = ruamel.yaml.composer.Composer
            self.Constructor = ruamel.yaml.constructor.RoundTripConstructor
        del setup_rt
        self.stream = None
        self.canonical = None
        self.old_indent = None
        self.width = None
        self.line_break = None
        self.map_indent = None
        self.sequence_indent = None
        self.sequence_dash_offset = 0
        self.compact_seq_seq = None
        self.compact_seq_map = None
        self.sort_base_mapping_type_on_output = None
        self.top_level_colon_align = None
        self.prefix_colon = None
        self.version = None
        self.preserve_quotes = None
        self.allow_duplicate_keys = False
        self.encoding = 'utf-8'
        self.explicit_start = None
        self.explicit_end = None
        self.tags = None
        self.default_style = None
        self.top_level_block_style_scalar_no_indent_error_1_1 = False
        self.scalar_after_indicator = None
        self.brace_single_entry_mapping_in_flow_sequence = False
        for module in self.plug_ins:
            if getattr(module, 'typ', None) in self.typ:
                typ_found += 1
                module.init_typ(self)
                break
        if typ_found == 0:
            raise NotImplementedError('typ "{}"not recognised (need to install plug-in?)'.format(self.typ))

    @property
    def reader(self):
        pass

    @property
    def scanner(self):
        pass

    @property
    def parser(self):
        pass

    @property
    def composer(self):
        pass

    @property
    def constructor(self):
        pass

    @property
    def resolver(self):
        pass

    @property
    def emitter(self):
        pass

    @property
    def serializer(self):
        pass

    @property
    def representer(self):
        pass

    def load(self, stream):
        """
        at this point you either have the non-pure Parser (which has its own reader and
        scanner) or you have the pure Parser.
        If the pure Parser is set, then set the Reader and Scanner, if not already set.
        If either the Scanner or Reader are set, you cannot use the non-pure Parser,
            so reset it to the pure parser and set the Reader resp. Scanner if necessary
        """
        pass

    def load_all(self, stream, _kw=enforce):
        pass

    def get_constructor_parser(self, stream):
        """
        the old cyaml needs special setup, and therefore the stream
        """
        pass

    def dump(self, data, stream=None, _kw=enforce, transform=None):
        pass

    def dump_all(self, documents, stream, _kw=enforce, transform=None):
        pass

    def Xdump_all(self, documents, stream, _kw=enforce, transform=None):
        """
        Serialize a sequence of Python objects into a YAML stream.
        """
        pass

    def get_serializer_representer_emitter(self, stream, tlca):
        pass

    def map(self, **kw):
        pass

    def seq(self, *args):
        pass

    def official_plug_ins(self):
        pass

    def register_class(self, cls):
        """
        register a class for dumping loading
        - if it has attribute yaml_tag use that to register, else use class name
        - if it has methods to_yaml/from_yaml use those to dump/load else dump attributes
          as mapping
        """
        pass

    def parse(self, stream):
        """
        Parse a YAML stream and produce parsing events.
        """
        pass

    def __enter__(self):
        self._context_manager = YAMLContextManager(self)
        return self

    def __exit__(self, typ, value, traceback):
        if typ:
            nprint('typ', typ)
        self._context_manager.teardown_output()
        self._context_manager = None

    def _indent(self, mapping=None, sequence=None, offset=None):
        pass

    @property
    def indent(self):
        pass

    @indent.setter
    def indent(self, val):
        pass

    @property
    def block_seq_indent(self):
        pass

    @block_seq_indent.setter
    def block_seq_indent(self, val):
        pass

    def compact(self, seq_seq=None, seq_map=None):
        pass

class YAMLContextManager(object):

    def __init__(self, yaml, transform=None):
        self._yaml = yaml
        self._output_inited = False
        self._output_path = None
        self._output = self._yaml._output
        self._transform = transform
        if not hasattr(self._output, 'write') and hasattr(self._output, 'open'):
            self._output_path = self._output
            self._output = self._output_path.open('w')
        if self._transform is not None:
            self._fstream = self._output
            if self._yaml.encoding is None:
                self._output = StringIO()
            else:
                self._output = BytesIO()

    def teardown_output(self):
        pass

    def init_output(self, first_data):
        pass

    def dump(self, data):
        pass

def yaml_object(yml):
    """ decorator for classes that needs to dump/load objects
    The tag for such objects is taken from the class attribute yaml_tag (or the
    class name in lowercase in case unavailable)
    If methods to_yaml and/or from_yaml are available, these are called for dumping resp.
    loading, default routines (dumping a mapping of the attributes) used otherwise.
    """
    pass

def scan(stream, Loader=Loader):
    """
    Scan a YAML stream and produce scanning tokens.
    """
    pass

def parse(stream, Loader=Loader):
    """
    Parse a YAML stream and produce parsing events.
    """
    pass

def compose(stream, Loader=Loader):
    """
    Parse the first YAML document in a stream
    and produce the corresponding representation tree.
    """
    pass

def compose_all(stream, Loader=Loader):
    """
    Parse all YAML documents in a stream
    and produce corresponding representation trees.
    """
    pass

def load(stream, Loader=None, version=None, preserve_quotes=None):
    """
    Parse the first YAML document in a stream
    and produce the corresponding Python object.
    """
    pass

def load_all(stream, Loader=None, version=None, preserve_quotes=None):
    """
    Parse all YAML documents in a stream
    and produce corresponding Python objects.
    """
    pass

def safe_load(stream, version=None):
    """
    Parse the first YAML document in a stream
    and produce the corresponding Python object.
    Resolve only basic YAML tags.
    """
    pass

def safe_load_all(stream, version=None):
    """
    Parse all YAML documents in a stream
    and produce corresponding Python objects.
    Resolve only basic YAML tags.
    """
    pass

def round_trip_load(stream, version=None, preserve_quotes=None):
    """
    Parse the first YAML document in a stream
    and produce the corresponding Python object.
    Resolve only basic YAML tags.
    """
    pass

def round_trip_load_all(stream, version=None, preserve_quotes=None):
    """
    Parse all YAML documents in a stream
    and produce corresponding Python objects.
    Resolve only basic YAML tags.
    """
    pass

def emit(events, stream=None, Dumper=Dumper, canonical=None, indent=None, width=None, allow_unicode=None, line_break=None):
    """
    Emit YAML parsing events into a stream.
    If stream is None, return the produced string instead.
    """
    pass
enc = None if PY3 else 'utf-8'

def serialize_all(nodes, stream=None, Dumper=Dumper, canonical=None, indent=None, width=None, allow_unicode=None, line_break=None, encoding=enc, explicit_start=None, explicit_end=None, version=None, tags=None):
    """
    Serialize a sequence of representation trees into a YAML stream.
    If stream is None, return the produced string instead.
    """
    pass

def serialize(node, stream=None, Dumper=Dumper, **kwds):
    """
    Serialize a representation tree into a YAML stream.
    If stream is None, return the produced string instead.
    """
    pass

def dump_all(documents, stream=None, Dumper=Dumper, default_style=None, default_flow_style=None, canonical=None, indent=None, width=None, allow_unicode=None, line_break=None, encoding=enc, explicit_start=None, explicit_end=None, version=None, tags=None, block_seq_indent=None, top_level_colon_align=None, prefix_colon=None):
    """
    Serialize a sequence of Python objects into a YAML stream.
    If stream is None, return the produced string instead.
    """
    pass

def dump(data, stream=None, Dumper=Dumper, default_style=None, default_flow_style=None, canonical=None, indent=None, width=None, allow_unicode=None, line_break=None, encoding=enc, explicit_start=None, explicit_end=None, version=None, tags=None, block_seq_indent=None):
    """
    Serialize a Python object into a YAML stream.
    If stream is None, return the produced string instead.

    default_style ∈ None, '', '"', "'", '|', '>'

    """
    pass

def safe_dump_all(documents, stream=None, **kwds):
    """
    Serialize a sequence of Python objects into a YAML stream.
    Produce only basic YAML tags.
    If stream is None, return the produced string instead.
    """
    pass

def safe_dump(data, stream=None, **kwds):
    """
    Serialize a Python object into a YAML stream.
    Produce only basic YAML tags.
    If stream is None, return the produced string instead.
    """
    pass

def round_trip_dump(data, stream=None, Dumper=RoundTripDumper, default_style=None, default_flow_style=None, canonical=None, indent=None, width=None, allow_unicode=None, line_break=None, encoding=enc, explicit_start=None, explicit_end=None, version=None, tags=None, block_seq_indent=None, top_level_colon_align=None, prefix_colon=None):
    pass

def add_implicit_resolver(tag, regexp, first=None, Loader=None, Dumper=None, resolver=Resolver):
    """
    Add an implicit scalar detector.
    If an implicit scalar value matches the given regexp,
    the corresponding tag is assigned to the scalar.
    first is a sequence of possible initial characters or None.
    """
    pass

def add_path_resolver(tag, path, kind=None, Loader=None, Dumper=None, resolver=Resolver):
    """
    Add a path based resolver for the given tag.
    A path is a list of keys that forms a path
    to a node in the representation tree.
    Keys can be string values, integers, or None.
    """
    pass

def add_constructor(tag, object_constructor, Loader=None, constructor=Constructor):
    """
    Add an object constructor for the given tag.
    object_onstructor is a function that accepts a Loader instance
    and a node object and produces the corresponding Python object.
    """
    pass

def add_multi_constructor(tag_prefix, multi_constructor, Loader=None, constructor=Constructor):
    """
    Add a multi-constructor for the given tag prefix.
    Multi-constructor is called for a node if its tag starts with tag_prefix.
    Multi-constructor accepts a Loader instance, a tag suffix,
    and a node object and produces the corresponding Python object.
    """
    pass

def add_representer(data_type, object_representer, Dumper=None, representer=Representer):
    """
    Add a representer for the given type.
    object_representer is a function accepting a Dumper instance
    and an instance of the given data type
    and producing the corresponding representation node.
    """
    pass

def add_multi_representer(data_type, multi_representer, Dumper=None, representer=Representer):
    """
    Add a representer for the given type.
    multi_representer is a function accepting a Dumper instance
    and an instance of the given data type or subtype
    and producing the corresponding representation node.
    """
    pass

class YAMLObjectMetaclass(type):
    """
    The metaclass for YAMLObject.
    """

    def __init__(cls, name, bases, kwds):
        super(YAMLObjectMetaclass, cls).__init__(name, bases, kwds)
        if 'yaml_tag' in kwds and kwds['yaml_tag'] is not None:
            cls.yaml_constructor.add_constructor(cls.yaml_tag, cls.from_yaml)
            cls.yaml_representer.add_representer(cls, cls.to_yaml)

class YAMLObject(with_metaclass(YAMLObjectMetaclass)):
    """
    An object that can dump itself to a YAML stream
    and load itself from a YAML stream.
    """
    __slots__ = ()
    yaml_constructor = Constructor
    yaml_representer = Representer
    yaml_tag = None
    yaml_flow_style = None

    @classmethod
    def from_yaml(cls, constructor, node):
        """
        Convert a representation node to a Python object.
        """
        pass

    @classmethod
    def to_yaml(cls, representer, data):
        """
        Convert a Python object to a representation node.
        """
        pass