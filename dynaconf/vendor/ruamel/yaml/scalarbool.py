from __future__ import print_function, absolute_import, division, unicode_literals
"\nYou cannot subclass bool, and this is necessary for round-tripping anchored\nbool values (and also if you want to preserve the original way of writing)\n\nbool.__bases__ is type 'int', so that is what is used as the basis for ScalarBoolean as well.\n\nYou can use these in an if statement, but not when testing equivalence\n"
from .anchor import Anchor
if False:
    from typing import Text, Any, Dict, List
__all__ = ['ScalarBoolean']

class ScalarBoolean(int):

    def __new__(cls, *args, **kw):
        anchor = kw.pop('anchor', None)
        b = int.__new__(cls, *args, **kw)
        if anchor is not None:
            b.yaml_set_anchor(anchor, always_dump=True)
        return b

    @property
    def anchor(self):
        pass

    def yaml_anchor(self, any=False):
        pass

    def yaml_set_anchor(self, value, always_dump=False):
        pass