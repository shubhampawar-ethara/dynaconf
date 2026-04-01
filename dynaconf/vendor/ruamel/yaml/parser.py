from __future__ import absolute_import
from .error import MarkedYAMLError
from .tokens import *
from .events import *
from .scanner import Scanner, RoundTripScanner, ScannerError
from .compat import utf8, nprint, nprintf
if False:
    from typing import Any, Dict, Optional, List
__all__ = ['Parser', 'RoundTripParser', 'ParserError']

class ParserError(MarkedYAMLError):
    pass

class Parser(object):
    DEFAULT_TAGS = {u'!': u'!', u'!!': u'tag:yaml.org,2002:'}

    def __init__(self, loader):
        self.loader = loader
        if self.loader is not None and getattr(self.loader, '_parser', None) is None:
            self.loader._parser = self
        self.reset_parser()

    def reset_parser(self):
        pass

    def dispose(self):
        pass

    @property
    def scanner(self):
        pass

    @property
    def resolver(self):
        pass

    def check_event(self, *choices):
        pass

    def peek_event(self):
        pass

    def get_event(self):
        pass

    def parse_stream_start(self):
        pass

    def parse_implicit_document_start(self):
        pass

    def parse_document_start(self):
        pass

    def parse_document_end(self):
        pass

    def parse_document_content(self):
        pass

    def process_directives(self):
        pass

    def parse_block_node(self):
        pass

    def parse_flow_node(self):
        pass

    def parse_block_node_or_indentless_sequence(self):
        pass

    def transform_tag(self, handle, suffix):
        pass

    def parse_node(self, block=False, indentless_sequence=False):
        pass

    def parse_block_sequence_first_entry(self):
        pass

    def parse_block_sequence_entry(self):
        pass

    def parse_indentless_sequence_entry(self):
        pass

    def parse_block_mapping_first_key(self):
        pass

    def parse_block_mapping_key(self):
        pass

    def parse_block_mapping_value(self):
        pass

    def parse_flow_sequence_first_entry(self):
        pass

    def parse_flow_sequence_entry(self, first=False):
        pass

    def parse_flow_sequence_entry_mapping_key(self):
        pass

    def parse_flow_sequence_entry_mapping_value(self):
        pass

    def parse_flow_sequence_entry_mapping_end(self):
        pass

    def parse_flow_mapping_first_key(self):
        pass

    def parse_flow_mapping_key(self, first=False):
        pass

    def parse_flow_mapping_value(self):
        pass

    def parse_flow_mapping_empty_value(self):
        pass

    def process_empty_scalar(self, mark, comment=None):
        pass

class RoundTripParser(Parser):
    """roundtrip is a safe loader, that wants to see the unmangled tag"""

    def transform_tag(self, handle, suffix):
        pass