"""Parse the corpus markdown into blocks and fields, and emit it back.

Reading and writing are deliberately separate from tokenising: this module only
cares about block boundaries and field boundaries, so the emitted markdown is a
function of the block list alone.
"""

import re

__all__ = ["Block", "parse", "emit", "census_cells", "FIELD_ORDER", "STRATA"]

FIELD_ORDER = ("Stmt", "Type", "Sema", "Proof", "DOI")

STRATA = ["BT", "QB", "BO", "FR", "HD", "AT", "IT", "MO", "AR", "ST", "HZ",
          "GL", "SY", "SG", "CR", "U"]

# the symbol list may itself contain brackets -- e.g. [\mathfrak{m}_{[2]},...] --
# so the capture runs to the last ']' on the line rather than the first
_HDR = re.compile(r"^(?P<kind>[ADTM])\.(?:(?P<strata>[A-Z]{2})\.(?P<tier>\d+)\.(?P<seq>\d+)|(?P<n>\d+))"
                  r"\s*\[(?P<sym>.*)\]\s*$")
_FIELD = re.compile(r"^(Stmt|Type|Sema|Proof|DOI):[ \t]?(?P<rest>.*)$")
# the annex writes its cells as second-level headings carrying an FT id
_CELL = re.compile(r"^#{2,4}[ \t]+(?P<id>FT\.\d+)\b", re.M)


class Block:
    """One formal block: its identity, its symbol list, and its fields."""

    __slots__ = ("id", "kind", "strata", "tier", "seq", "symbol", "fields")

    def __init__(self, bid, kind, strata, tier, seq, symbol, fields):
        self.id = bid
        self.kind = kind
        self.strata = strata
        self.tier = tier
        self.seq = seq
        self.symbol = symbol
        self.fields = fields          # list of (name, text) in document order

    @property
    def sort_key(self):
        if self.kind == "A":
            return (0, 0, 0, 0, self.seq)
        si = STRATA.index(self.strata) if self.strata in STRATA else 99
        # an M block states the standard mathematics its tier leans on, so it
        # reads before the definitions and theorems of that tier.
        rank = {"M": 0, "D": 1, "T": 2}[self.kind]
        return (1, si, self.tier, rank, self.seq)

    def field(self, name):
        for k, v in self.fields:
            if k == name:
                return v
        return None

    def __repr__(self):
        return f"<Block {self.id} {[k for k, _ in self.fields]}>"


def parse(text):
    """Split markdown into blocks, preserving field order and field text."""
    blocks = []
    cur = None
    field = None
    buf = []

    def flush_field():
        nonlocal field, buf
        if cur is not None and field is not None:
            cur.fields.append((field, "\n".join(buf).strip("\n")))
        field = None
        buf = []

    for line in text.split("\n"):
        m = _HDR.match(line)
        if m:
            flush_field()
            if cur is not None:
                blocks.append(cur)
            k = m.group("kind")
            if k == "A":
                bid = f"A.{m.group('n')}"
                strata, tier, seq = None, None, int(m.group("n"))
            else:
                strata, tier, seq = m.group("strata"), int(m.group("tier")), int(m.group("seq"))
                bid = f"{k}.{strata}.{tier}.{seq}"
            cur = Block(bid, k, strata, tier, seq, m.group("sym"), [])
            continue
        fm = _FIELD.match(line)
        if fm and cur is not None:
            flush_field()
            field = fm.group(1)
            buf = [fm.group("rest")] if fm.group("rest") else []
            continue
        if field is not None:
            buf.append(line)
    flush_field()
    if cur is not None:
        blocks.append(cur)
    return blocks


def census_cells(text):
    """The census annex's cell ids, in document order.

    The annex is a separate document with its own heading shape, so it has its
    own reader. With `parse` it makes up the whole id universe an id may come
    from: a checker names a block or an annex cell, and nothing else.
    """
    return [m.group("id") for m in _CELL.finditer(text)]


def emit(blocks):
    """Render blocks as canonical markdown. One block in, one block out."""
    out = []
    for b in blocks:
        out.append(f"{b.id} [{b.symbol}]")
        for name, text in b.fields:
            if "\n" in text:
                out.append(f"{name}:")
                out.append(text)
            elif text:
                out.append(f"{name}: {text}")
            else:
                out.append(f"{name}:")
        out.append("")
    return "\n".join(out)