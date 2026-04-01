from __future__ import absolute_import, print_function
import warnings
from .error import MarkedYAMLError, ReusedAnchorWarning
from .compat import utf8, nprint, nprintf
from .events import StreamStartEvent, StreamEndEvent, MappingStartEvent, MappingEndEvent, SequenceStartEvent, SequenceEndEvent, AliasEvent, ScalarEvent
from .nodes import MappingNode, ScalarNode, SequenceNode
if False:
    from typing import Any, Dict, Optional, List
__all__ = ['Composer', 'ComposerError']

class ComposerError(MarkedYAMLError):
    pass

class Composer(object):

    def __init__(self, loader=None):
        self.loader = loader
        if self.loader is not None and getattr(self.loader, '_composer', None) is None:
            self.loader._composer = self
        self.anchors = {}

    @property
    def parser(self):
        pass

    @property
    def resolver(self):
        pass

    def check_node(self):
        pass

    def get_node(self):
        pass

    def get_single_node(self):
        pass

    def compose_document(self):
        pass

    def compose_node(self, parent, index):
        pass

    def compose_scalar_node(self, anchor):
        pass

    def compose_sequence_node(self, anchor):
        pass

    def compose_mapping_node(self, anchor):
        pass

    def check_end_doc_comment(self, end_event, node):
        pass