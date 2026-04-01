from __future__ import absolute_import
from .error import YAMLError
from .compat import nprint, DBG_NODE, dbg, string_types, nprintf
from .util import RegExp
from .events import StreamStartEvent, StreamEndEvent, MappingStartEvent, MappingEndEvent, SequenceStartEvent, SequenceEndEvent, AliasEvent, ScalarEvent, DocumentStartEvent, DocumentEndEvent
from .nodes import MappingNode, ScalarNode, SequenceNode
if False:
    from typing import Any, Dict, Union, Text, Optional
    from .compat import VersionType
__all__ = ['Serializer', 'SerializerError']

class SerializerError(YAMLError):
    pass

class Serializer(object):
    ANCHOR_TEMPLATE = u'id%03d'
    ANCHOR_RE = RegExp(u'id(?!000$)\\d{3,}')

    def __init__(self, encoding=None, explicit_start=None, explicit_end=None, version=None, tags=None, dumper=None):
        self.dumper = dumper
        if self.dumper is not None:
            self.dumper._serializer = self
        self.use_encoding = encoding
        self.use_explicit_start = explicit_start
        self.use_explicit_end = explicit_end
        if isinstance(version, string_types):
            self.use_version = tuple(map(int, version.split('.')))
        else:
            self.use_version = version
        self.use_tags = tags
        self.serialized_nodes = {}
        self.anchors = {}
        self.last_anchor_id = 0
        self.closed = None
        self._templated_id = None

    @property
    def emitter(self):
        pass

    @property
    def resolver(self):
        pass

    def open(self):
        pass

    def close(self):
        pass

    def serialize(self, node):
        pass

    def anchor_node(self, node):
        pass

    def generate_anchor(self, node):
        pass

    def serialize_node(self, node, parent, index):
        pass

def templated_id(s):
    pass