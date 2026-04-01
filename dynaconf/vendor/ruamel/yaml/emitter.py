from __future__ import absolute_import
from __future__ import print_function
import sys
from .error import YAMLError, YAMLStreamError
from .events import *
from .compat import utf8, text_type, PY2, nprint, dbg, DBG_EVENT, check_anchorname_char
if False:
    from typing import Any, Dict, List, Union, Text, Tuple, Optional
    from .compat import StreamType
__all__ = ['Emitter', 'EmitterError']

class EmitterError(YAMLError):
    pass

class ScalarAnalysis(object):

    def __init__(self, scalar, empty, multiline, allow_flow_plain, allow_block_plain, allow_single_quoted, allow_double_quoted, allow_block):
        self.scalar = scalar
        self.empty = empty
        self.multiline = multiline
        self.allow_flow_plain = allow_flow_plain
        self.allow_block_plain = allow_block_plain
        self.allow_single_quoted = allow_single_quoted
        self.allow_double_quoted = allow_double_quoted
        self.allow_block = allow_block

class Indents(object):

    def __init__(self):
        self.values = []

    def append(self, val, seq):
        pass

    def pop(self):
        pass

    def last_seq(self):
        pass

    def seq_flow_align(self, seq_indent, column):
        pass

    def __len__(self):
        return len(self.values)

class Emitter(object):
    DEFAULT_TAG_PREFIXES = {u'!': u'!', u'tag:yaml.org,2002:': u'!!'}
    MAX_SIMPLE_KEY_LENGTH = 128

    def __init__(self, stream, canonical=None, indent=None, width=None, allow_unicode=None, line_break=None, block_seq_indent=None, top_level_colon_align=None, prefix_colon=None, brace_single_entry_mapping_in_flow_sequence=None, dumper=None):
        self.dumper = dumper
        if self.dumper is not None and getattr(self.dumper, '_emitter', None) is None:
            self.dumper._emitter = self
        self.stream = stream
        self.encoding = None
        self.allow_space_break = None
        self.states = []
        self.state = self.expect_stream_start
        self.events = []
        self.event = None
        self.indents = Indents()
        self.indent = None
        self.flow_context = []
        self.root_context = False
        self.sequence_context = False
        self.mapping_context = False
        self.simple_key_context = False
        self.line = 0
        self.column = 0
        self.whitespace = True
        self.indention = True
        self.compact_seq_seq = True
        self.compact_seq_map = True
        self.no_newline = None
        self.open_ended = False
        self.colon = u':'
        self.prefixed_colon = self.colon if prefix_colon is None else prefix_colon + self.colon
        self.brace_single_entry_mapping_in_flow_sequence = brace_single_entry_mapping_in_flow_sequence
        self.canonical = canonical
        self.allow_unicode = allow_unicode
        self.unicode_supplementary = sys.maxunicode > 65535
        self.sequence_dash_offset = block_seq_indent if block_seq_indent else 0
        self.top_level_colon_align = top_level_colon_align
        self.best_sequence_indent = 2
        self.requested_indent = indent
        if indent and 1 < indent < 10:
            self.best_sequence_indent = indent
        self.best_map_indent = self.best_sequence_indent
        self.best_width = 80
        if width and width > self.best_sequence_indent * 2:
            self.best_width = width
        self.best_line_break = u'\n'
        if line_break in [u'\r', u'\n', u'\r\n']:
            self.best_line_break = line_break
        self.tag_prefixes = None
        self.prepared_anchor = None
        self.prepared_tag = None
        self.analysis = None
        self.style = None
        self.scalar_after_indicator = True

    @property
    def stream(self):
        pass

    @stream.setter
    def stream(self, val):
        pass

    @property
    def serializer(self):
        pass

    @property
    def flow_level(self):
        pass

    def dispose(self):
        pass

    def emit(self, event):
        pass

    def need_more_events(self):
        pass

    def need_events(self, count):
        pass

    def increase_indent(self, flow=False, sequence=None, indentless=False):
        pass

    def expect_stream_start(self):
        pass

    def expect_nothing(self):
        pass

    def expect_first_document_start(self):
        pass

    def expect_document_start(self, first=False):
        pass

    def expect_document_end(self):
        pass

    def expect_document_root(self):
        pass

    def expect_node(self, root=False, sequence=False, mapping=False, simple_key=False):
        pass

    def expect_alias(self):
        pass

    def expect_scalar(self):
        pass

    def expect_flow_sequence(self):
        pass

    def expect_first_flow_sequence_item(self):
        pass

    def expect_flow_sequence_item(self):
        pass

    def expect_flow_mapping(self, single=False):
        pass

    def expect_first_flow_mapping_key(self):
        pass

    def expect_flow_mapping_key(self):
        pass

    def expect_flow_mapping_simple_value(self):
        pass

    def expect_flow_mapping_value(self):
        pass

    def expect_block_sequence(self):
        pass

    def expect_first_block_sequence_item(self):
        pass

    def expect_block_sequence_item(self, first=False):
        pass

    def expect_block_mapping(self):
        pass

    def expect_first_block_mapping_key(self):
        pass

    def expect_block_mapping_key(self, first=False):
        pass

    def expect_block_mapping_simple_value(self):
        pass

    def expect_block_mapping_value(self):
        pass

    def check_empty_sequence(self):
        pass

    def check_empty_mapping(self):
        pass

    def check_empty_document(self):
        pass

    def check_simple_key(self):
        pass

    def process_anchor(self, indicator):
        pass

    def process_tag(self):
        pass

    def choose_scalar_style(self):
        pass

    def process_scalar(self):
        pass

    def prepare_version(self, version):
        pass

    def prepare_tag_handle(self, handle):
        pass

    def prepare_tag_prefix(self, prefix):
        pass

    def prepare_tag(self, tag):
        pass

    def prepare_anchor(self, anchor):
        pass

    def analyze_scalar(self, scalar):
        pass

    def flush_stream(self):
        pass

    def write_stream_start(self):
        pass

    def write_stream_end(self):
        pass

    def write_indicator(self, indicator, need_whitespace, whitespace=False, indention=False):
        pass

    def write_indent(self):
        pass

    def write_line_break(self, data=None):
        pass

    def write_version_directive(self, version_text):
        pass

    def write_tag_directive(self, handle_text, prefix_text):
        pass

    def write_single_quoted(self, text, split=True):
        pass
    ESCAPE_REPLACEMENTS = {u'\x00': u'0', u'\x07': u'a', u'\x08': u'b', u'\t': u't', u'\n': u'n', u'\x0b': u'v', u'\x0c': u'f', u'\r': u'r', u'\x1b': u'e', u'"': u'"', u'\\': u'\\', u'\x85': u'N', u'\xa0': u'_', u'\u2028': u'L', u'\u2029': u'P'}

    def write_double_quoted(self, text, split=True):
        pass

    def determine_block_hints(self, text):
        pass

    def write_folded(self, text):
        pass

    def write_literal(self, text, comment=None):
        pass

    def write_plain(self, text, split=True):
        pass

    def write_comment(self, comment, pre=False):
        pass

    def write_pre_comment(self, event):
        pass

    def write_post_comment(self, event):
        pass