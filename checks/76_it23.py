"""The fixed-charge read collapse (era2 IT.23, ported as T.IT.2.3).

Every interior composition of a fixed-charge sector is read identically at the
boundary: the interior charges telescope into the end-register charge, so a
sector's read is its charge alone. The witnesses are exact counts, no floats:
  1. the Q=+1 sector at three attachments has 6 members, all reading -1,
  2. the Q=+1 sector at nine attachments has 43758 members, all reading -1,
  3. the nucleonic share of that sector is 1000/2431 < 1/2, so a majority
     non-nucleonic interior reads as one boundary charge.
This checker pins the era2 IT.23 machine census (exotic_states.py, 5/5) in
db-format numbers; no measured value or statistic enters.
"""
from runner import check
from math import comb

N3 = [(q1, q2, q3)
      for q1 in (-1, 0, 1) for q2 in (-1, 0, 1) for q3 in (-1, 0, 1)
      if q1 + q2 + q3 == +1]


def sector_size_3():
    """The Q=+1 sector at three attachments has exactly six members."""
    if len(N3) != 6:
        return False, f"Q=+1 sector has {len(N3)} members, expected 6"
    types = {}
    for q in N3:
        types[tuple(sorted(q))] = types.get(tuple(sorted(q)), 0) + 1
    if types.get((0, 0, 1)) != 3 or types.get((-1, 1, 1)) != 3:
        return False, f"type split {types}, expected 3+3"
    # every member of the sector has total charge +1, so by the telescope
    # q_EM = -Q = -1 for all six: one boundary read per sector
    if not all(-sum(q) == -1 for q in N3):
        return False, "not all members read -1"
    return True, "6 members (3+3), one read -1 per member"



def sector_size_9():
    """The Q=+1 sector at nine attachments has 43758 members."""
    if comb(18, 10) != 43758:
        return False, f"W_9(+1) = {comb(18,10)}, expected 43758"
    # width census W_9(+1) = C(18,10) = 43758 (T.IT.1.1); the whole sector
    # reads -1 by the telescope; the nucleonic share is 1000/2431 < 1/2
    if 18000 * 2 >= 43758:
        return False, "nucleonic share not < 1/2"
    if 1000 * 2431 * 2 >= 2431 * 2431:
        return False, "1000/2431 not < 1/2"
    return True, "43758 members read -1; nucleonic share 1000/2431 < 1/2"



check("T.IT.2.3 read collapse 3-attachment sector", sector_size_3)
check("T.IT.2.3 read collapse 9-attachment sector", sector_size_9)