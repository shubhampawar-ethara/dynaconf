from __future__ import print_function, absolute_import, division, unicode_literals
from .compat import no_limit_int
from .anchor import Anchor
if False:
    from typing import Text, Any, Dict, List
__all__ = ['ScalarInt', 'BinaryInt', 'OctalInt', 'HexInt', 'HexCapsInt', 'DecimalInt']

class ScalarInt(no_limit_int):

    def __new__(cls, *args, **kw):
        width = kw.pop('width', None)
        underscore = kw.pop('underscore', None)
        anchor = kw.pop('anchor', None)
        v = no_limit_int.__new__(cls, *args, **kw)
        v._width = width
        v._underscore = underscore
        if anchor is not None:
            v.yaml_set_anchor(anchor, always_dump=True)
        return v

    def __iadd__(self, a):
        x = type(self)(self + a)
        x._width = self._width
        x._underscore = self._underscore[:] if self._underscore is not None else None
        return x

    def __ifloordiv__(self, a):
        x = type(self)(self // a)
        x._width = self._width
        x._underscore = self._underscore[:] if self._underscore is not None else None
        return x

    def __imul__(self, a):
        x = type(self)(self * a)
        x._width = self._width
        x._underscore = self._underscore[:] if self._underscore is not None else None
        return x

    def __ipow__(self, a):
        x = type(self)(self ** a)
        x._width = self._width
        x._underscore = self._underscore[:] if self._underscore is not None else None
        return x

    def __isub__(self, a):
        x = type(self)(self - a)
        x._width = self._width
        x._underscore = self._underscore[:] if self._underscore is not None else None
        return x

    @property
    def anchor(self):
        pass

    def yaml_anchor(self, any=False):
        pass

    def yaml_set_anchor(self, value, always_dump=False):
        pass

class BinaryInt(ScalarInt):

    def __new__(cls, value, width=None, underscore=None, anchor=None):
        return ScalarInt.__new__(cls, value, width=width, underscore=underscore, anchor=anchor)

class OctalInt(ScalarInt):

    def __new__(cls, value, width=None, underscore=None, anchor=None):
        return ScalarInt.__new__(cls, value, width=width, underscore=underscore, anchor=anchor)

class HexInt(ScalarInt):
    """uses lower case (a-f)"""

    def __new__(cls, value, width=None, underscore=None, anchor=None):
        return ScalarInt.__new__(cls, value, width=width, underscore=underscore, anchor=anchor)

class HexCapsInt(ScalarInt):
    """uses upper case (A-F)"""

    def __new__(cls, value, width=None, underscore=None, anchor=None):
        return ScalarInt.__new__(cls, value, width=width, underscore=underscore, anchor=anchor)

class DecimalInt(ScalarInt):
    """needed if anchor"""

    def __new__(cls, value, width=None, underscore=None, anchor=None):
        return ScalarInt.__new__(cls, value, width=width, underscore=underscore, anchor=anchor)