from __future__ import print_function, absolute_import, division, unicode_literals
from .error import MarkedYAMLError
from .tokens import *
from .compat import utf8, unichr, PY3, check_anchorname_char, nprint
if False:
    from typing import Any, Dict, Optional, List, Union, Text
    from .compat import VersionType
__all__ = ['Scanner', 'RoundTripScanner', 'ScannerError']
_THE_END = '\n\x00\r\x85\u2028\u2029'
_THE_END_SPACE_TAB = ' \n\x00\t\r\x85\u2028\u2029'
_SPACE_TAB = ' \t'

class ScannerError(MarkedYAMLError):
    pass

class SimpleKey(object):

    def __init__(self, token_number, required, index, line, column, mark):
        self.token_number = token_number
        self.required = required
        self.index = index
        self.line = line
        self.column = column
        self.mark = mark

class Scanner(object):

    def __init__(self, loader=None):
        """Initialize the scanner."""
        self.loader = loader
        if self.loader is not None and getattr(self.loader, '_scanner', None) is None:
            self.loader._scanner = self
        self.reset_scanner()
        self.first_time = False
        self.yaml_version = None

    @property
    def flow_level(self):
        pass

    def reset_scanner(self):
        pass

    @property
    def reader(self):
        pass

    @property
    def scanner_processing_version(self):
        pass

    def check_token(self, *choices):
        pass

    def peek_token(self):
        pass

    def get_token(self):
        pass

    def need_more_tokens(self):
        pass

    def fetch_comment(self, comment):
        pass

    def fetch_more_tokens(self):
        pass

    def next_possible_simple_key(self):
        pass

    def stale_possible_simple_keys(self):
        pass

    def save_possible_simple_key(self):
        pass

    def remove_possible_simple_key(self):
        pass

    def unwind_indent(self, column):
        pass

    def add_indent(self, column):
        pass

    def fetch_stream_start(self):
        pass

    def fetch_stream_end(self):
        pass

    def fetch_directive(self):
        pass

    def fetch_document_start(self):
        pass

    def fetch_document_end(self):
        pass

    def fetch_document_indicator(self, TokenClass):
        pass

    def fetch_flow_sequence_start(self):
        pass

    def fetch_flow_mapping_start(self):
        pass

    def fetch_flow_collection_start(self, TokenClass, to_push):
        pass

    def fetch_flow_sequence_end(self):
        pass

    def fetch_flow_mapping_end(self):
        pass

    def fetch_flow_collection_end(self, TokenClass):
        pass

    def fetch_flow_entry(self):
        pass

    def fetch_block_entry(self):
        pass

    def fetch_key(self):
        pass

    def fetch_value(self):
        pass

    def fetch_alias(self):
        pass

    def fetch_anchor(self):
        pass

    def fetch_tag(self):
        pass

    def fetch_literal(self):
        pass

    def fetch_folded(self):
        pass

    def fetch_block_scalar(self, style):
        pass

    def fetch_single(self):
        pass

    def fetch_double(self):
        pass

    def fetch_flow_scalar(self, style):
        pass

    def fetch_plain(self):
        pass

    def check_directive(self):
        pass

    def check_document_start(self):
        pass

    def check_document_end(self):
        pass

    def check_block_entry(self):
        pass

    def check_key(self):
        pass

    def check_value(self):
        pass

    def check_plain(self):
        pass

    def scan_to_next_token(self):
        pass

    def scan_directive(self):
        pass

    def scan_directive_name(self, start_mark):
        pass

    def scan_yaml_directive_value(self, start_mark):
        pass

    def scan_yaml_directive_number(self, start_mark):
        pass

    def scan_tag_directive_value(self, start_mark):
        pass

    def scan_tag_directive_handle(self, start_mark):
        pass

    def scan_tag_directive_prefix(self, start_mark):
        pass

    def scan_directive_ignored_line(self, start_mark):
        pass

    def scan_anchor(self, TokenClass):
        pass

    def scan_tag(self):
        pass

    def scan_block_scalar(self, style, rt=False):
        pass

    def scan_block_scalar_indicators(self, start_mark):
        pass

    def scan_block_scalar_ignored_line(self, start_mark):
        pass

    def scan_block_scalar_indentation(self):
        pass

    def scan_block_scalar_breaks(self, indent):
        pass

    def scan_flow_scalar(self, style):
        pass
    ESCAPE_REPLACEMENTS = {'0': '\x00', 'a': '\x07', 'b': '\x08', 't': '\t', '\t': '\t', 'n': '\n', 'v': '\x0b', 'f': '\x0c', 'r': '\r', 'e': '\x1b', ' ': ' ', '"': '"', '/': '/', '\\': '\\', 'N': '\x85', '_': '\xa0', 'L': '\u2028', 'P': '\u2029'}
    ESCAPE_CODES = {'x': 2, 'u': 4, 'U': 8}

    def scan_flow_scalar_non_spaces(self, double, start_mark):
        pass

    def scan_flow_scalar_spaces(self, double, start_mark):
        pass

    def scan_flow_scalar_breaks(self, double, start_mark):
        pass

    def scan_plain(self):
        pass

    def scan_plain_spaces(self, indent, start_mark):
        pass

    def scan_tag_handle(self, name, start_mark):
        pass

    def scan_tag_uri(self, name, start_mark):
        pass

    def scan_uri_escapes(self, name, start_mark):
        pass

    def scan_line_break(self):
        pass

class RoundTripScanner(Scanner):

    def check_token(self, *choices):
        pass

    def peek_token(self):
        pass

    def _gather_comments(self):
        """combine multiple comment lines"""
        pass

    def get_token(self):
        pass

    def fetch_comment(self, comment):
        pass

    def scan_to_next_token(self):
        pass

    def scan_line_break(self, empty_line=False):
        pass

    def scan_block_scalar(self, style, rt=True):
        pass