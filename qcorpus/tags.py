"""The external-methods register.

These labels appear inside `\\text{...}` and are not blocks: they name a body of
mathematics a proof leans on. They are kept as their own table and also recorded
as citation rows of kind 'tag', so every dependency -- internal or external --
is in one place.

The corpus never defines these labels, so each description below is inferred from
the use it accompanies -- the two are recorded together so the inference can be
checked rather than trusted:

    SC  always an irreducibility hypothesis concluding a scalar commutant
        (T.QB.0.10 writes the hypothesis out: "C^2 SU(2)-irr.")
    HR  existence and uniqueness of the Haar measure on a compact group, and the
        measure of a measure-zero set (T.BT.3.4)
    JN  convexity applied to a mean: f(mean) <= mean(f) (T.QB.2.2, T.QB.2.4)
    PL  contraposition, (X => P) => (~P => ~X), in the refutation clause
        (T.BO.4.4)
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
    "SC": "Schur's lemma",
    "HR": "Haar measure",
    "JN": "Jensen's inequality",
    "PL": "propositional logic",
}


def describe(tag):
    """The register entry, or None when the label's meaning is not established."""
    return TAG_NOTES.get(tag)


def known(tag):
    return TAG_NOTES.get(tag) is not None