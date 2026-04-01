from __future__ import print_function, absolute_import, division, unicode_literals
from .compat import text_type
from .anchor import Anchor
if False:
    from typing import Text, Any, Dict, List
__all__ = ['ScalarString', 'LiteralScalarString', 'FoldedScalarString', 'SingleQuotedScalarString', 'DoubleQuotedScalarString', 'PlainScalarString', 'PreservedScalarString']

class ScalarString(text_type):
    __slots__ = Anchor.attrib

    def __new__(cls, *args, **kw):
        anchor = kw.pop('anchor', None)
        ret_val = text_type.__new__(cls, *args, **kw)
        if anchor is not None:
            ret_val.yaml_set_anchor(anchor, always_dump=True)
        return ret_val

    def replace(self, old, new, maxreplace=-1):
        pass

    @property
    def anchor(self):
        pass

    def yaml_anchor(self, any=False):
        pass

    def yaml_set_anchor(self, value, always_dump=False):
        pass

class LiteralScalarString(ScalarString):
    __slots__ = 'comment'
    style = '|'

    def __new__(cls, value, anchor=None):
        return ScalarString.__new__(cls, value, anchor=anchor)
PreservedScalarString = LiteralScalarString

class FoldedScalarString(ScalarString):
    __slots__ = ('fold_pos', 'comment')
    style = '>'

    def __new__(cls, value, anchor=None):
        return ScalarString.__new__(cls, value, anchor=anchor)

class SingleQuotedScalarString(ScalarString):
    __slots__ = ()
    style = "'"

    def __new__(cls, value, anchor=None):
        return ScalarString.__new__(cls, value, anchor=anchor)

class DoubleQuotedScalarString(ScalarString):
    __slots__ = ()
    style = '"'

    def __new__(cls, value, anchor=None):
        return ScalarString.__new__(cls, value, anchor=anchor)

class PlainScalarString(ScalarString):
    __slots__ = ()
    style = ''

    def __new__(cls, value, anchor=None):
        return ScalarString.__new__(cls, value, anchor=anchor)

def preserve_literal(s):
    pass

def walk_tree(base, map=None):
    """
    the routine here walks over a simple yaml tree (recursing in
    dict values and list items) and converts strings that
    have multiple lines to literal scalars

    You can also provide an explicit (ordered) mapping for multiple transforms
    (first of which is executed):
        map = ruamel.yaml.compat.ordereddict
        map['
'] = preserve_literal
        map[':'] = SingleQuotedScalarString
        walk_tree(data, map=map)
    """
    pass