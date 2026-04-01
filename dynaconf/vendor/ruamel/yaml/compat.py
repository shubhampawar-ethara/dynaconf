from __future__ import print_function
import sys
import os
import types
import traceback
from abc import abstractmethod
if False:
    from typing import Any, Dict, Optional, List, Union, BinaryIO, IO, Text, Tuple
    from typing import Optional
_DEFAULT_YAML_VERSION = (1, 2)
try:
    from ruamel.ordereddict import ordereddict
except:
    try:
        from collections import OrderedDict
    except ImportError:
        from ordereddict import OrderedDict

    class ordereddict(OrderedDict):
        if not hasattr(OrderedDict, 'insert'):

            def insert(self, pos, key, value):
                pass
PY2 = sys.version_info[0] == 2
PY3 = sys.version_info[0] == 3
if PY3:

    def utf8(s):
        pass

    def to_str(s):
        pass

    def to_unicode(s):
        pass
else:
    if False:
        unicode = str

    def utf8(s):
        pass

    def to_str(s):
        pass

    def to_unicode(s):
        pass
if PY3:
    string_types = str
    integer_types = int
    class_types = type
    text_type = str
    binary_type = bytes
    MAXSIZE = sys.maxsize
    unichr = chr
    import io
    StringIO = io.StringIO
    BytesIO = io.BytesIO
    no_limit_int = int
    from collections.abc import Hashable, MutableSequence, MutableMapping, Mapping
else:
    string_types = basestring
    integer_types = (int, long)
    class_types = (type, types.ClassType)
    text_type = unicode
    binary_type = str
    unichr = unichr
    from StringIO import StringIO as _StringIO
    StringIO = _StringIO
    import cStringIO
    BytesIO = cStringIO.StringIO
    no_limit_int = long
    from collections import Hashable, MutableSequence, MutableMapping, Mapping
if False:
    StreamType = Any
    StreamTextType = StreamType
    VersionType = Union[List[int], str, Tuple[int, int]]
if PY3:
    builtins_module = 'builtins'
else:
    builtins_module = '__builtin__'
UNICODE_SIZE = 4 if sys.maxunicode > 65535 else 2

def with_metaclass(meta, *bases):
    """Create a base class with a metaclass."""
    pass
DBG_TOKEN = 1
DBG_EVENT = 2
DBG_NODE = 4
_debug = None
if 'RUAMELDEBUG' in os.environ:
    _debugx = os.environ.get('RUAMELDEBUG')
    if _debugx is None:
        _debug = 0
    else:
        _debug = int(_debugx)
if bool(_debug):

    class ObjectCounter(object):

        def __init__(self):
            self.map = {}

        def __call__(self, k):
            self.map[k] = self.map.get(k, 0) + 1

        def dump(self):
            pass
    object_counter = ObjectCounter()

def dbg(val=None):
    pass

class Nprint(object):

    def __init__(self, file_name=None):
        self._max_print = None
        self._count = None
        self._file_name = file_name

    def __call__(self, *args, **kw):
        if not bool(_debug):
            return
        out = sys.stdout if self._file_name is None else open(self._file_name, 'a')
        dbgprint = print
        kw1 = kw.copy()
        kw1['file'] = out
        dbgprint(*args, **kw1)
        out.flush()
        if self._max_print is not None:
            if self._count is None:
                self._count = self._max_print
            self._count -= 1
            if self._count == 0:
                dbgprint('forced exit\n')
                traceback.print_stack()
                out.flush()
                sys.exit(0)
        if self._file_name:
            out.close()

    def set_max_print(self, i):
        pass
nprint = Nprint()
nprintf = Nprint('/var/tmp/ruamel.yaml.log')

def check_namespace_char(ch):
    pass

def check_anchorname_char(ch):
    pass

def version_tnf(t1, t2=None):
    """
    return True if ruamel.yaml version_info < t1, None if t2 is specified and bigger else False
    """
    pass

class MutableSliceableSequence(MutableSequence):
    __slots__ = ()

    def __getitem__(self, index):
        if not isinstance(index, slice):
            return self.__getsingleitem__(index)
        return type(self)([self[i] for i in range(*index.indices(len(self)))])

    def __setitem__(self, index, value):
        if not isinstance(index, slice):
            return self.__setsingleitem__(index, value)
        assert iter(value)
        if index.step is None:
            del self[index.start:index.stop]
            for elem in reversed(value):
                self.insert(0 if index.start is None else index.start, elem)
        else:
            range_parms = index.indices(len(self))
            nr_assigned_items = (range_parms[1] - range_parms[0] - 1) // range_parms[2] + 1
            if nr_assigned_items < len(value):
                raise TypeError('too many elements in value {} < {}'.format(nr_assigned_items, len(value)))
            elif nr_assigned_items > len(value):
                raise TypeError('not enough elements in value {} > {}'.format(nr_assigned_items, len(value)))
            for idx, i in enumerate(range(*range_parms)):
                self[i] = value[idx]

    def __delitem__(self, index):
        if not isinstance(index, slice):
            return self.__delsingleitem__(index)
        for i in reversed(range(*index.indices(len(self)))):
            del self[i]

    @abstractmethod
    def __getsingleitem__(self, index):
        raise IndexError

    @abstractmethod
    def __setsingleitem__(self, index, value):
        raise IndexError

    @abstractmethod
    def __delsingleitem__(self, index):
        raise IndexError