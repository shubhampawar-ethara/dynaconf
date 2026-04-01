from __future__ import absolute_import, print_function
'\nstuff to deal with comments and formatting on dict/list/ordereddict/set\nthese are not really related, formatting could be factored out as\na separate base\n'
import sys
import copy
from .compat import ordereddict
from .compat import PY2, string_types, MutableSliceableSequence
from .scalarstring import ScalarString
from .anchor import Anchor
if PY2:
    from collections import MutableSet, Sized, Set, Mapping
else:
    from collections.abc import MutableSet, Sized, Set, Mapping
if False:
    from typing import Any, Dict, Optional, List, Union, Optional, Iterator
__all__ = ['CommentedSeq', 'CommentedKeySeq', 'CommentedMap', 'CommentedOrderedMap', 'CommentedSet', 'comment_attrib', 'merge_attrib']
comment_attrib = '_yaml_comment'
format_attrib = '_yaml_format'
line_col_attrib = '_yaml_line_col'
merge_attrib = '_yaml_merge'
tag_attrib = '_yaml_tag'

class Comment(object):
    __slots__ = ('comment', '_items', '_end', '_start')
    attrib = comment_attrib

    def __init__(self):
        self.comment = None
        self._items = {}
        self._end = []

    def __str__(self):
        if bool(self._end):
            end = ',\n  end=' + str(self._end)
        else:
            end = ''
        return 'Comment(comment={0},\n  items={1}{2})'.format(self.comment, self._items, end)

    @property
    def items(self):
        pass

    @property
    def end(self):
        pass

    @end.setter
    def end(self, value):
        pass

    @property
    def start(self):
        pass

    @start.setter
    def start(self, value):
        pass

def NoComment():
    pass

class Format(object):
    __slots__ = ('_flow_style',)
    attrib = format_attrib

    def __init__(self):
        self._flow_style = None

    def set_flow_style(self):
        pass

    def set_block_style(self):
        pass

    def flow_style(self, default=None):
        """if default (the flow_style) is None, the flow style tacked on to
        the object explicitly will be taken. If that is None as well the
        default flow style rules the format down the line, or the type
        of the constituent values (simple -> flow, map/list -> block)"""
        pass

class LineCol(object):
    attrib = line_col_attrib

    def __init__(self):
        self.line = None
        self.col = None
        self.data = None

    def add_kv_line_col(self, key, data):
        pass

    def key(self, k):
        pass

    def value(self, k):
        pass

    def _kv(self, k, x0, x1):
        pass

    def item(self, idx):
        pass

    def add_idx_line_col(self, key, data):
        pass

class Tag(object):
    """store tag information for roundtripping"""
    __slots__ = ('value',)
    attrib = tag_attrib

    def __init__(self):
        self.value = None

    def __repr__(self):
        return '{0.__class__.__name__}({0.value!r})'.format(self)

class CommentedBase(object):

    @property
    def ca(self):
        pass

    def yaml_end_comment_extend(self, comment, clear=False):
        pass

    def yaml_key_comment_extend(self, key, comment, clear=False):
        pass

    def yaml_value_comment_extend(self, key, comment, clear=False):
        pass

    def yaml_set_start_comment(self, comment, indent=0):
        """overwrites any preceding comment lines on an object
        expects comment to be without `#` and possible have multiple lines
        """
        pass

    def yaml_set_comment_before_after_key(self, key, before=None, indent=0, after=None, after_indent=None):
        """
        expects comment (before/after) to be without `#` and possible have multiple lines
        """
        pass

    @property
    def fa(self):
        """format attribute

        set_flow_style()/set_block_style()"""
        pass

    def yaml_add_eol_comment(self, comment, key=NoComment, column=None):
        """
        there is a problem as eol comments should start with ' #'
        (but at the beginning of the line the space doesn't have to be before
        the #. The column index is for the # mark
        """
        pass

    @property
    def lc(self):
        pass

    def _yaml_set_line_col(self, line, col):
        pass

    def _yaml_set_kv_line_col(self, key, data):
        pass

    def _yaml_set_idx_line_col(self, key, data):
        pass

    @property
    def anchor(self):
        pass

    def yaml_anchor(self):
        pass

    def yaml_set_anchor(self, value, always_dump=False):
        pass

    @property
    def tag(self):
        pass

    def yaml_set_tag(self, value):
        pass

    def copy_attributes(self, t, memo=None):
        pass

    def _yaml_add_eol_comment(self, comment, key):
        pass

    def _yaml_get_pre_comment(self):
        pass

    def _yaml_get_column(self, key):
        pass

class CommentedSeq(MutableSliceableSequence, list, CommentedBase):
    __slots__ = (Comment.attrib, '_lst')

    def __init__(self, *args, **kw):
        list.__init__(self, *args, **kw)

    def __getsingleitem__(self, idx):
        return list.__getitem__(self, idx)

    def __setsingleitem__(self, idx, value):
        if idx < len(self):
            if isinstance(value, string_types) and (not isinstance(value, ScalarString)) and isinstance(self[idx], ScalarString):
                value = type(self[idx])(value)
        list.__setitem__(self, idx, value)

    def __delsingleitem__(self, idx=None):
        list.__delitem__(self, idx)
        self.ca.items.pop(idx, None)
        for list_index in sorted(self.ca.items):
            if list_index < idx:
                continue
            self.ca.items[list_index - 1] = self.ca.items.pop(list_index)

    def __len__(self):
        return list.__len__(self)

    def insert(self, idx, val):
        """the comments after the insertion have to move forward"""
        pass

    def extend(self, val):
        pass

    def __eq__(self, other):
        return list.__eq__(self, other)

    def _yaml_add_comment(self, comment, key=NoComment):
        pass

    def _yaml_add_eol_comment(self, comment, key):
        pass

    def _yaml_get_columnX(self, key):
        pass

    def _yaml_get_column(self, key):
        pass

    def _yaml_get_pre_comment(self):
        pass

    def __deepcopy__(self, memo):
        res = self.__class__()
        memo[id(self)] = res
        for k in self:
            res.append(copy.deepcopy(k, memo))
            self.copy_attributes(res, memo=memo)
        return res

    def __add__(self, other):
        return list.__add__(self, other)

    def sort(self, key=None, reverse=False):
        pass

    def __repr__(self):
        return list.__repr__(self)

class CommentedKeySeq(tuple, CommentedBase):
    """This primarily exists to be able to roundtrip keys that are sequences"""

    def _yaml_add_comment(self, comment, key=NoComment):
        pass

    def _yaml_add_eol_comment(self, comment, key):
        pass

    def _yaml_get_columnX(self, key):
        pass

    def _yaml_get_column(self, key):
        pass

    def _yaml_get_pre_comment(self):
        pass

class CommentedMapView(Sized):
    __slots__ = ('_mapping',)

    def __init__(self, mapping):
        self._mapping = mapping

    def __len__(self):
        count = len(self._mapping)
        return count

class CommentedMapKeysView(CommentedMapView, Set):
    __slots__ = ()

    @classmethod
    def _from_iterable(self, it):
        pass

    def __contains__(self, key):
        return key in self._mapping

    def __iter__(self):
        for x in self._mapping:
            yield x

class CommentedMapItemsView(CommentedMapView, Set):
    __slots__ = ()

    @classmethod
    def _from_iterable(self, it):
        pass

    def __contains__(self, item):
        key, value = item
        try:
            v = self._mapping[key]
        except KeyError:
            return False
        else:
            return v == value

    def __iter__(self):
        for key in self._mapping._keys():
            yield (key, self._mapping[key])

class CommentedMapValuesView(CommentedMapView):
    __slots__ = ()

    def __contains__(self, value):
        for key in self._mapping:
            if value == self._mapping[key]:
                return True
        return False

    def __iter__(self):
        for key in self._mapping._keys():
            yield self._mapping[key]

class CommentedMap(ordereddict, CommentedBase):
    __slots__ = (Comment.attrib, '_ok', '_ref')

    def __init__(self, *args, **kw):
        self._ok = set()
        self._ref = []
        ordereddict.__init__(self, *args, **kw)

    def _yaml_add_comment(self, comment, key=NoComment, value=NoComment):
        """values is set to key to indicate a value attachment of comment"""
        pass

    def _yaml_add_eol_comment(self, comment, key):
        """add on the value line, with value specified by the key"""
        pass

    def _yaml_get_columnX(self, key):
        pass

    def _yaml_get_column(self, key):
        pass

    def _yaml_get_pre_comment(self):
        pass

    def update(self, vals):
        pass

    def insert(self, pos, key, value, comment=None):
        """insert key value into given position
        attach comment if provided
        """
        pass

    def mlget(self, key, default=None, list_ok=False):
        """multi-level get that expects dicts within dicts"""
        pass

    def __getitem__(self, key):
        try:
            return ordereddict.__getitem__(self, key)
        except KeyError:
            for merged in getattr(self, merge_attrib, []):
                if key in merged[1]:
                    return merged[1][key]
            raise

    def __setitem__(self, key, value):
        if key in self:
            if isinstance(value, string_types) and (not isinstance(value, ScalarString)) and isinstance(self[key], ScalarString):
                value = type(self[key])(value)
        ordereddict.__setitem__(self, key, value)
        self._ok.add(key)

    def _unmerged_contains(self, key):
        pass

    def __contains__(self, key):
        return bool(ordereddict.__contains__(self, key))

    def get(self, key, default=None):
        pass

    def __repr__(self):
        return ordereddict.__repr__(self).replace('CommentedMap', 'ordereddict')

    def non_merged_items(self):
        pass

    def __delitem__(self, key):
        self._ok.discard(key)
        ordereddict.__delitem__(self, key)
        for referer in self._ref:
            referer.update_key_value(key)

    def __iter__(self):
        for x in ordereddict.__iter__(self):
            yield x

    def _keys(self):
        pass

    def __len__(self):
        return int(ordereddict.__len__(self))

    def __eq__(self, other):
        return bool(dict(self) == other)
    if PY2:

        def keys(self):
            pass

        def iterkeys(self):
            pass

        def viewkeys(self):
            pass
    else:

        def keys(self):
            pass
    if PY2:

        def _values(self):
            pass

        def values(self):
            pass

        def itervalues(self):
            pass

        def viewvalues(self):
            pass
    else:

        def values(self):
            pass

    def _items(self):
        pass
    if PY2:

        def items(self):
            pass

        def iteritems(self):
            pass

        def viewitems(self):
            pass
    else:

        def items(self):
            pass

    @property
    def merge(self):
        pass

    def copy(self):
        pass

    def add_referent(self, cm):
        pass

    def add_yaml_merge(self, value):
        pass

    def update_key_value(self, key):
        pass

    def __deepcopy__(self, memo):
        res = self.__class__()
        memo[id(self)] = res
        for k in self:
            res[k] = copy.deepcopy(self[k], memo)
        self.copy_attributes(res, memo=memo)
        return res

@classmethod
def raise_immutable(cls, *args, **kwargs):
    pass

class CommentedKeyMap(CommentedBase, Mapping):
    __slots__ = (Comment.attrib, '_od')
    'This primarily exists to be able to roundtrip keys that are mappings'

    def __init__(self, *args, **kw):
        if hasattr(self, '_od'):
            raise_immutable(self)
        try:
            self._od = ordereddict(*args, **kw)
        except TypeError:
            if PY2:
                self._od = ordereddict(args[0].items())
            else:
                raise
    __delitem__ = __setitem__ = clear = pop = popitem = setdefault = update = raise_immutable

    def __getitem__(self, index):
        return self._od[index]

    def __iter__(self):
        for x in self._od.__iter__():
            yield x

    def __len__(self):
        return len(self._od)

    def __hash__(self):
        return hash(tuple(self.items()))

    def __repr__(self):
        if not hasattr(self, merge_attrib):
            return self._od.__repr__()
        return 'ordereddict(' + repr(list(self._od.items())) + ')'

    @classmethod
    def fromkeys(keys, v=None):
        pass

    def _yaml_add_comment(self, comment, key=NoComment):
        pass

    def _yaml_add_eol_comment(self, comment, key):
        pass

    def _yaml_get_columnX(self, key):
        pass

    def _yaml_get_column(self, key):
        pass

    def _yaml_get_pre_comment(self):
        pass

class CommentedOrderedMap(CommentedMap):
    __slots__ = (Comment.attrib,)

class CommentedSet(MutableSet, CommentedBase):
    __slots__ = (Comment.attrib, 'odict')

    def __init__(self, values=None):
        self.odict = ordereddict()
        MutableSet.__init__(self)
        if values is not None:
            self |= values

    def _yaml_add_comment(self, comment, key=NoComment, value=NoComment):
        """values is set to key to indicate a value attachment of comment"""
        pass

    def _yaml_add_eol_comment(self, comment, key):
        """add on the value line, with value specified by the key"""
        pass

    def add(self, value):
        """Add an element."""
        pass

    def discard(self, value):
        """Remove an element.  Do not raise an exception if absent."""
        pass

    def __contains__(self, x):
        return x in self.odict

    def __iter__(self):
        for x in self.odict:
            yield x

    def __len__(self):
        return len(self.odict)

    def __repr__(self):
        return 'set({0!r})'.format(self.odict.keys())

class TaggedScalar(CommentedBase):

    def __init__(self, value=None, style=None, tag=None):
        self.value = value
        self.style = style
        if tag is not None:
            self.yaml_set_tag(tag)

    def __str__(self):
        return self.value

def dump_comments(d, name='', sep='.', out=sys.stdout):
    """
    recursively dump comments, all but the toplevel preceded by the path
    in dotted form x.0.a
    """
    pass