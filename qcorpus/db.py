"""The corpus database: schema and connection.

Tokens are the single representation of a field -- there is no text column to
drift out of step with the index. `emit` reconstructs the markdown from
`field_token`, and the parity tests compare token streams rather than strings,
so any disagreement is caught at the level it would occur.

Tables:

    block         one row per block, in reading order, with its annotation
    field         which fields a block has, and in what order
    token         the vocabulary; text is unique, kind is fixed
    field_token   the ordered token list of each field, with its `sp` flag
    citation      every dependency, internal (`block`) or external (`tag`)
    tag           the external-methods register
    symbol_master one row per distinct declared symbol, its declarer, and its
                  plain meaning — the symbol master table, derived at ingest
"""

import sqlite3

__all__ = ["SCHEMA", "connect", "create"]

SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE block (
    id          TEXT PRIMARY KEY,
    kind        TEXT NOT NULL CHECK (kind IN ('A','D','T','M')),
    strata      TEXT,
    tier        INTEGER,
    seq         INTEGER NOT NULL,
    symbol      TEXT NOT NULL,
    ord         INTEGER NOT NULL UNIQUE,
    name        TEXT,
    field_kind  TEXT CHECK (field_kind IN ('Phys','Math')),
    annotation  TEXT
);

CREATE TABLE field (
    block_id    TEXT NOT NULL REFERENCES block(id) ON DELETE CASCADE,
    name        TEXT NOT NULL CHECK (name IN ('Stmt','Type','Sema','Proof','DOI')),
    pos         INTEGER NOT NULL,
    ntok        INTEGER NOT NULL,
    PRIMARY KEY (block_id, name)
);

CREATE TABLE token (
    id          INTEGER PRIMARY KEY,
    text        TEXT NOT NULL UNIQUE,
    kind        TEXT NOT NULL CHECK (kind IN ('cmd','char','cite','tag','text'))
);

CREATE TABLE field_token (
    block_id    TEXT NOT NULL,
    field       TEXT NOT NULL,
    pos         INTEGER NOT NULL,
    token_id    INTEGER NOT NULL REFERENCES token(id),
    sp          INTEGER NOT NULL CHECK (sp IN (0,1)),
    nl          INTEGER NOT NULL CHECK (nl IN (0,1)),
    PRIMARY KEY (block_id, field, pos),
    FOREIGN KEY (block_id, field) REFERENCES field(block_id, name) ON DELETE CASCADE
);

CREATE TABLE tag (
    name        TEXT PRIMARY KEY,
    note        TEXT
);

CREATE TABLE citation (
    block_id    TEXT NOT NULL REFERENCES block(id) ON DELETE CASCADE,
    field       TEXT NOT NULL,
    row         INTEGER NOT NULL,
    ord         INTEGER NOT NULL,
    kind        TEXT NOT NULL CHECK (kind IN ('block','tag')),
    target      TEXT NOT NULL,
    literal     TEXT NOT NULL,
    PRIMARY KEY (block_id, field, row, ord)
);

CREATE TABLE symbol_master (
    symbol    TEXT PRIMARY KEY,
    declarer  TEXT NOT NULL REFERENCES block(id),
    meaning   TEXT NOT NULL,
    strata    TEXT NOT NULL,
    ord       INTEGER NOT NULL
);
CREATE INDEX symbol_master_declarer ON symbol_master(declarer);
CREATE INDEX symbol_master_strata   ON symbol_master(strata);

CREATE INDEX field_token_vocab ON field_token(token_id);
CREATE INDEX citation_target   ON citation(target);
CREATE INDEX citation_kind     ON citation(kind);
"""


def create(path=":memory:"):
    """Open a connection with the schema applied. ':memory:' is the default."""
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


connect = create