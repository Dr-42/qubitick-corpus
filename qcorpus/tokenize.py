"""Tokeniser for the formal corpus.

The corpus is pure symbols. This module turns a field into an ordered list of
tokens; nothing about grouping or precedence is modelled, because nothing needs
it: every consumer (indexing, duplicate detection, emission) works off the
linear order.

Three kinds:

    cmd   a control sequence, including \\begin{...} and \\end{...}
    char  one brace, sign, digit run or letter run
    text  the inside of a \\text{...} span -- the only place language lives

`sp` records that the token was preceded by whitespace, so `detokenize` is
exact and no offsets are needed. Whitespace is canonicalised to none-or-one
space on the way in.
"""

import re

__all__ = ["Tok", "tokenize", "detokenize", "canonicalise", "KINDS", "BASE_KINDS"]

KINDS = ("cmd", "char", "text", "cite", "tag")
BASE_KINDS = ("cmd", "char", "text")   # what the tokeniser itself emits

_CMD_NAME = re.compile(r"[A-Za-z]+")
_ALNUM = re.compile(r"[A-Za-z]+|[0-9]+")
_ENV = re.compile(r"\\(begin|end)\{[A-Za-z*]+\}")


class Tok:
    """One token: its text, its kind, and whether whitespace preceded it."""

    __slots__ = ("text", "kind", "sp", "nl")

    def __init__(self, text, kind, sp=False, nl=False):
        assert kind in KINDS, kind
        self.text = text
        self.kind = kind
        self.sp = sp
        self.nl = nl

    @property
    def inner(self):
        """For `text` tokens, the language inside the braces; else the text."""
        if self.kind == "text" and self.text.startswith("\\text{") and self.text.endswith("}"):
            return self.text[6:-1]
        return self.text

    def __eq__(self, other):
        return (isinstance(other, Tok)
                and self.text == other.text
                and self.kind == other.kind
                and self.sp == other.sp and self.nl == other.nl)

    def __hash__(self):
        return hash((self.text, self.kind, self.sp, self.nl))

    def __repr__(self):
        return f"Tok({self.text!r}, {self.kind}, sp={self.sp}, nl={self.nl})"


def tokenize(s):
    """Split a field into tokens. Lossless up to whitespace canonicalisation."""
    toks = []
    i, n = 0, len(s)
    sp = False
    nl = False
    while i < n:
        c = s[i]

        if c.isspace():
            sp = True
            if c == "\n":
                nl = True
            i += 1
            continue

        if c == "\\":
            # \text{...} is one token: brace-match it so nested braces stay inside
            if s.startswith("\\text{", i):
                j = i + 6
                depth = 1
                while j < n and depth:
                    if s[j] == "{":
                        depth += 1
                    elif s[j] == "}":
                        depth -= 1
                    j += 1
                toks.append(Tok(s[i:j], "text", sp, nl))
                sp = nl = False
                i = j
                continue
            # \begin{env} / \end{env} is one token
            m = _ENV.match(s, i)
            if m:
                toks.append(Tok(m.group(0), "cmd", sp, nl))
                sp = nl = False
                i = m.end()
                continue
            # a named control sequence
            m = _CMD_NAME.match(s, i + 1)
            if m:
                toks.append(Tok(s[i:m.end()], "cmd", sp, nl))
                sp = nl = False
                i = m.end()
                continue
            # a single-symbol control sequence: \, \\ \{ \! \  ...
            toks.append(Tok(s[i:i + 2], "cmd", sp, nl))
            sp = nl = False
            i += 2
            continue

        m = _ALNUM.match(s, i)
        if m:
            toks.append(Tok(m.group(0), "char", sp, nl))
            sp = nl = False
            i = m.end()
            continue

        toks.append(Tok(c, "char", sp, nl))
        sp = nl = False
        i += 1
    return toks


def detokenize(toks):
    """Rebuild the string. Exact inverse of `tokenize` on canonical input."""
    out = []
    for t in toks:
        if t.nl and out:
            out.append("\n")
        elif t.sp and out:
            out.append(" ")
        out.append(t.text)
    return "".join(out)


def canonicalise(s):
    """Whitespace-normalised form: the target of the round-trip."""
    return detokenize(tokenize(s))