from __future__ import print_function
import sys
from .compat import string_types
if False:
    from typing import Dict, Any, Text

class Node(object):
    __slots__ = ('tag', 'value', 'start_mark', 'end_mark', 'comment', 'anchor')

    def __init__(self, tag, value, start_mark, end_mark, comment=None, anchor=None):
        self.tag = tag
        self.value = value
        self.start_mark = start_mark
        self.end_mark = end_mark
        self.comment = comment
        self.anchor = anchor

    def __repr__(self):
        value = self.value
        value = repr(value)
        return '%s(tag=%r, value=%s)' % (self.__class__.__name__, self.tag, value)

    def dump(self, indent=0):
        pass

class ScalarNode(Node):
    """
    styles:
      ? -> set() ? key, no value
      " -> double quoted
      ' -> single quoted
      | -> literal style
      > -> folding style
    """
    __slots__ = ('style',)
    id = 'scalar'

    def __init__(self, tag, value, start_mark=None, end_mark=None, style=None, comment=None, anchor=None):
        Node.__init__(self, tag, value, start_mark, end_mark, comment=comment, anchor=anchor)
        self.style = style

class CollectionNode(Node):
    __slots__ = ('flow_style',)

    def __init__(self, tag, value, start_mark=None, end_mark=None, flow_style=None, comment=None, anchor=None):
        Node.__init__(self, tag, value, start_mark, end_mark, comment=comment)
        self.flow_style = flow_style
        self.anchor = anchor

class SequenceNode(CollectionNode):
    __slots__ = ()
    id = 'sequence'

class MappingNode(CollectionNode):
    __slots__ = ('merge',)
    id = 'mapping'

    def __init__(self, tag, value, start_mark=None, end_mark=None, flow_style=None, comment=None, anchor=None):
        CollectionNode.__init__(self, tag, value, start_mark, end_mark, flow_style, comment, anchor)
        self.merge = None