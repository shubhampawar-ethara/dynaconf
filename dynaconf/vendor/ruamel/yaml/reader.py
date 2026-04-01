from __future__ import absolute_import
import codecs
from .error import YAMLError, FileMark, StringMark, YAMLStreamError
from .compat import text_type, binary_type, PY3, UNICODE_SIZE
from .util import RegExp
if False:
    from typing import Any, Dict, Optional, List, Union, Text, Tuple, Optional
__all__ = ['Reader', 'ReaderError']

class ReaderError(YAMLError):

    def __init__(self, name, position, character, encoding, reason):
        self.name = name
        self.character = character
        self.position = position
        self.encoding = encoding
        self.reason = reason

    def __str__(self):
        if isinstance(self.character, binary_type):
            return '\'%s\' codec can\'t decode byte #x%02x: %s\n  in "%s", position %d' % (self.encoding, ord(self.character), self.reason, self.name, self.position)
        else:
            return 'unacceptable character #x%04x: %s\n  in "%s", position %d' % (self.character, self.reason, self.name, self.position)

class Reader(object):

    def __init__(self, stream, loader=None):
        self.loader = loader
        if self.loader is not None and getattr(self.loader, '_reader', None) is None:
            self.loader._reader = self
        self.reset_reader()
        self.stream = stream

    def reset_reader(self):
        pass

    @property
    def stream(self):
        pass

    @stream.setter
    def stream(self, val):
        pass

    def peek(self, index=0):
        pass

    def prefix(self, length=1):
        pass

    def forward_1_1(self, length=1):
        pass

    def forward(self, length=1):
        pass

    def get_mark(self):
        pass

    def determine_encoding(self):
        pass
    if UNICODE_SIZE == 2:
        NON_PRINTABLE = RegExp(u'[^\t\n\r -~\x85\xa0-\ud7ff\ue000-�]')
    else:
        NON_PRINTABLE = RegExp(u'[^\t\n\r -~\x85\xa0-\ud7ff\ue000-�𐀀-\U0010ffff]')
    _printable_ascii = ('\t\n\r' + ''.join(map(chr, range(32, 127)))).encode('ascii')

    @classmethod
    def _get_non_printable_ascii(cls, data):
        pass

    @classmethod
    def _get_non_printable_regex(cls, data):
        pass

    @classmethod
    def _get_non_printable(cls, data):
        pass

    def check_printable(self, data):
        pass

    def update(self, length):
        pass

    def update_raw(self, size=None):
        pass