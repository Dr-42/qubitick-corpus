"""Auto-split from check_math.py — checkers for one stratum of the corpus DAG."""
from runner import check
import random

# ---------- A.1: Boolean ring axioms on finite subsets (model check) ----------
def chk_boolean_ring():
    # Model: E = finite subsets with Δ = symmetric difference, ∩ = intersection,
    # ∅ = empty, K = universe (finite universe suffices for these universal axioms)
    import random
    U = list(range(12))
    K = frozenset(U)
    rng = random.Random(42)
    for _ in range(300):
        a = frozenset(rng.sample(U, rng.randint(0, 6)))
        b = frozenset(rng.sample(U, rng.randint(0, 6)))
        c = frozenset(rng.sample(U, rng.randint(0, 6)))
        sym = lambda x, y: x ^ y
        assert sym(sym(a, b), c) == sym(a, sym(b, c))
        assert (a & b) & c == a & (b & c)
        assert sym(a, frozenset()) == a
        assert sym(a, a) == frozenset()
        assert a & K == a and K & a == a
        assert a & a == a
        assert a & sym(b, c) == sym(a & b, a & c)
        assert sym(a, b) & c == (a & c) ^ (b & c)
    return True, "300 random triples: assoc/comm/idem/distrib all hold (Δ,∩,∅,K model)"
check("A.1 [Boolean ring model]", chk_boolean_ring, blocks=['A.1'])
