import textwrap
from contextlib import contextmanager

class TextWrapper(textwrap.TextWrapper):

    def _handle_long_word(self, reversed_chunks, cur_line, cur_len, width):
        pass

    @contextmanager
    def extra_indent(self, indent):
        pass

    def indent_only(self, text):
        pass