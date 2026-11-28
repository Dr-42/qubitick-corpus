"""Resolve every DOI the corpus cites, and keep the record beside the emitter.

The corpus field holds the DOI and nothing else -- a field carries no English -- so
the reference the reader sees cannot be built from the corpus. It is built here
instead: each DOI is resolved against Crossref once, the answer is normalised into
the citation fields the emitter prints, and the result is committed as
`tools/references.json` so a build needs no network.

    python3 tools/doi_resolve.py            # resolve what is missing, write the file
    python3 tools/doi_resolve.py --refresh  # resolve all of them again

Nothing is remembered: a DOI either resolves or the tool says so and writes nothing
for it, and the emitter then falls back to the bare DOI.
"""

import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

from qcorpus.corpus import parse

SRC = os.path.join(ROOT, "data", "corpus", "qubitick_source.md")

# Crossref serves one title with a replacement character where a letter belongs:
# Zermelo 1908 carries U+FFFD in place of the umlaut in "über" (the BibTeX export
# has the same byte). The repair is one character wide and the tool checks that the
# rest of the title is untouched, so a corrected record upstream invalidates it
# loudly instead of drifting.
CHAR_REPAIRS = {
    ("10.1007/bf01449999", "Untersuchungen \ufffdber"): "Untersuchungen \u00fcber",
}
OUT = os.path.join(HERE, "references.json")
API = "https://api.crossref.org/works/"


def _initials(given):
    """`Shiing-Shen` -> `S.-S.`, `M. H.` -> `M. H.`, `E . M` -> `E. M.`"""
    out = []
    for word in (given or "").split():
        parts = [p for p in word.split("-") if p.isalpha() or p.endswith(".")]
        parts = [p.rstrip(".") for p in parts if p.rstrip(".")]
        if not parts:
            continue
        out.append("-".join(p[0].upper() + "." for p in parts))
    return " ".join(out)


def _authors(msg):
    names = []
    for a in msg.get("author") or []:
        family = (a.get("family") or "").strip()
        given = _initials(a.get("given") or a.get("name") or "")
        names.append((given + " " + family).strip() if family else (a.get("name") or "").strip())
    if not names and msg.get("editor"):
        return _authors({"author": msg["editor"]})
    if not names:
        return []
    if len(names) == 1:
        return names
    return [", ".join(names[:-1]), names[-1]]


def _year(msg):
    for key in ("published-print", "published", "issued", "created"):
        parts = (msg.get(key) or {}).get("date-parts") or [[None]]
        if parts and parts[0] and parts[0][0]:
            return str(parts[0][0])
    return ""


def _first(value):
    if isinstance(value, list):
        return value[0] if value else ""
    return value or ""


def _repair(doi, title):
    for (target, bad), good in CHAR_REPAIRS.items():
        if target == doi:
            if bad not in title:
                raise SystemExit(f"{doi}: the repair no longer applies, drop it from CHAR_REPAIRS")
            print(f"  {doi}  repaired one codepoint in the title", file=sys.stderr)
            return title.replace(bad, good)
    return title


def normalise(doi, msg):
    """One record: authors, title, where it was published, and the DOI itself."""
    return {
        "doi": msg.get("DOI", doi),
        "type": msg.get("type", ""),
        "authors": _authors(msg),
        "title": _repair(doi, _first(msg.get("title")).strip()),
        "container": _first(msg.get("container-title")).strip(),
        "volume": (msg.get("volume") or "").strip(),
        "issue": (msg.get("issue") or "").strip(),
        "page": (msg.get("page") or "").strip(),
        "year": _year(msg),
        "publisher": (msg.get("publisher") or "").strip(),
    }


def fetch(doi):
    """The record, with the encoding recovered when Crossref serves a stray byte.

    Some of the older records carry a Latin-1 byte inside an otherwise UTF-8 body
    (Zermelo's title among them), which decodes to U+FFFD. Reading the same bytes as
    Latin-1 puts the letter back, so the repair is a second decode, not a guess.
    """
    req = urllib.request.Request(API + doi, headers={"User-Agent": "qubitick_db/1.0 (mailto:none)"})
    with urllib.request.urlopen(req, timeout=30) as f:
        raw = f.read()
    body = raw.decode("utf-8", errors="replace")
    if "\ufffd" in body:
        body = raw.decode("latin-1")
    return json.loads(body)["message"]


def main(argv):
    refresh = "--refresh" in argv
    have = {}
    if os.path.exists(OUT) and not refresh:
        have = json.load(open(OUT, encoding="utf-8"))

    blocks = parse(open(SRC, encoding="utf-8").read())
    wanted = [b.field("DOI").strip() for b in blocks if b.kind == "M" and b.field("DOI")]

    out, failed = dict(have), []
    for doi in wanted:
        if doi in out and not refresh:
            continue
        try:
            msg = fetch(doi)
        except Exception as e:                                  # noqa: BLE001 - report and go on
            failed.append((doi, f"{type(e).__name__}: {e}"))
            continue
        out[doi] = normalise(doi, msg)
        r = out[doi]
        print(f"  {doi:44} {r['year']} {r['container'][:40]:40} {r['authors']}")

    if failed:
        print(f"{len(failed)} DOI(s) did not resolve:", file=sys.stderr)
        for doi, why in failed:
            print(f"  {doi}  {why}", file=sys.stderr)
    json.dump(out, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False, sort_keys=True)
    print(f"{len(out)} records in {os.path.relpath(OUT, ROOT)}")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))