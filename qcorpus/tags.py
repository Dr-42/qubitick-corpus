"""The external-methods register.

These labels appear inside `\\text{...}` and are not blocks: they name a body of
mathematics a proof leans on. They are kept as their own table and also recorded
as citation rows of kind 'tag', so every dependency -- internal or external --
is in one place.

Descriptions are filled only where the label's use in this corpus makes the
meaning unambiguous. Unknown labels stay NULL rather than being guessed at.
"""

__all__ = ["TAG_NOTES", "describe", "known"]

TAG_NOTES = {
    "LA": "linear algebra",
    "AN": "analysis",
    "AL": "algebra",
    "CM": "combinatorics",
    "GT": "group theory",
    "DG": "differential geometry",
    "NT": "number theory",
    "PR": "probability",
    "ZFC": "Zermelo-Fraenkel set theory with choice",
    "PA": "Peano arithmetic",
    "FTA": "fundamental theorem of algebra",
    "SO3": "the rotation group SO(3) and its representations",
    "ST": "Stone representation",
    "GB": "Gauss-Bonnet",
    "SC": None,
    "HR": None,
    "JN": None,
    "PL": None,
}


def describe(tag):
    """The register entry, or None when the label's meaning is not established."""
    return TAG_NOTES.get(tag)


def known(tag):
    return TAG_NOTES.get(tag) is not None