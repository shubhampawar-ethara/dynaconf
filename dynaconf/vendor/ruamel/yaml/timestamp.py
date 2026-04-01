from __future__ import print_function, absolute_import, division, unicode_literals
import datetime
import copy
if False:
    from typing import Any, Dict, Optional, List

class TimeStamp(datetime.datetime):

    def __init__(self, *args, **kw):
        self._yaml = dict(t=False, tz=None, delta=0)

    def __new__(cls, *args, **kw):
        return datetime.datetime.__new__(cls, *args, **kw)

    def __deepcopy__(self, memo):
        ts = TimeStamp(self.year, self.month, self.day, self.hour, self.minute, self.second)
        ts._yaml = copy.deepcopy(self._yaml)
        return ts