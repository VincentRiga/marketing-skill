#!/usr/bin/env python3
"""brandintel: deterministic helpers for /branddesk:clearance, rebrand, portfolio and watch.

Standard library only. Pillow is optional and used by the `logo` command.
Everything printed is a heuristic or a consistency check. It orders the work; it
never decides a legal question.

Commands
  similarity A B [--lang it]        spelling, sound and containment metrics
  variants NAME [--lang it]         query variants for register searches
  logo A B                          perceptual hashes, silhouette, palette
  case init DIR --name N            create the case file scaffold
  case validate DIR                 schemas, evidence links, risk rules
  opinion FILE [--case DIR]         citation and wording checks on an opinion
  watch diff OLD NEW                compare two watch snapshots
  kb check                          integrity of the legal knowledge base
  kb get ID [--on YYYY-MM-DD]       one provision or case, with its status on a date
  kb list [--jurisdiction EU]       short listing
  kb render                         rebuild references/legal/law-map.md
  privacy DIR                       is the case folder exposed to git?
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEGAL = os.path.join(ROOT, "references", "legal")
KB = os.path.join(LEGAL, "kb")
SCHEMAS = os.path.join(LEGAL, "schemas")

RISKS = [
    "ABSOLUTE_REFUSAL_RISK", "RELATIVE_REFUSAL_RISK", "OPPOSITION_RISK",
    "INFRINGEMENT_RISK", "ENFORCEABILITY_WEAKNESS", "UNFAIR_COMPETITION_RISK",
    "COPYRIGHT_RISK", "DESIGN_RIGHT_RISK", "DOMAIN_DISPUTE_RISK",
    "LITIGATION_EXPOSURE", "INTERNATIONAL_EXPANSION_RISK",
    "COMMERCIAL_CONFUSION_RISK", "REBRANDING_URGENCY",
]
META = ["EVIDENCE_CONFIDENCE", "SOURCE_QUALITY", "SEARCH_COVERAGE", "LEGAL_UNCERTAINTY"]
# Scores that say "nobody will object". They need a real search behind them.
CONFLICT = {"RELATIVE_REFUSAL_RISK", "OPPOSITION_RISK", "INFRINGEMENT_RISK",
            "COMMERCIAL_CONFUSION_RISK", "UNFAIR_COMPETITION_RISK"}
LOW, HIGH, MIN_COVERAGE = 40, 75, 50

UNSETTLED = {"REQUIRES_VERIFICATION", "SECONDARY_SOURCE_ONLY", "UNVERIFIED"}


def load(path):
    with open(path, encoding="utf-8-sig") as handle:
        return json.load(handle)


def dump(path, data):
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


# --------------------------------------------------------------------------- text

def fold(text):
    """Lowercase, no accents, letters and digits only."""
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"[^\w]|_", "", text)


def levenshtein(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        prev, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            prev, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, prev + (x != y))
    return row[-1]


def damerau(a, b):
    """Optimal string alignment: Levenshtein plus adjacent swaps."""
    d = [[i + j if i * j == 0 else 0 for j in range(len(b) + 1)] for i in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            cost = a[i - 1] != b[j - 1]
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + cost)
            if i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]:
                d[i][j] = min(d[i][j], d[i - 2][j - 2] + 1)
    return d[len(a)][len(b)]


def jaro_winkler(a, b):
    if a == b:
        return 1.0
    if not a or not b:
        return 0.0
    window = max(max(len(a), len(b)) // 2 - 1, 0)
    used, hits = [False] * len(b), []
    for i, x in enumerate(a):
        for j in range(max(0, i - window), min(len(b), i + window + 1)):
            if not used[j] and b[j] == x:
                used[j] = True
                hits.append(x)
                break
    if not hits:
        return 0.0
    other = [b[j] for j in range(len(b)) if used[j]]
    swaps = sum(x != y for x, y in zip(hits, other)) / 2
    m = len(hits)
    jaro = (m / len(a) + m / len(b) + (m - swaps) / m) / 3
    prefix = 0
    for x, y in zip(a[:4], b[:4]):
        if x != y:
            break
        prefix += 1
    return jaro + prefix * 0.1 * (1 - jaro)


def ngram(a, b, n=2):
    def grams(s):
        return {s[i:i + n] for i in range(len(s) - n + 1)} or {s}
    x, y = grams(a), grams(b)
    return 2 * len(x & y) / (len(x) + len(y))


def common_affix(a, b):
    pre = len(os.path.commonprefix([a, b]))
    suf = len(os.path.commonprefix([a[::-1], b[::-1]]))
    return pre, suf


# Ordered rewrite rules: rough pronunciation, one symbol per sound. They cover the
# regular spelling rules of each language, not exceptions, stress or dialect.
PHONETIC = {
    "it": [(r"ph", "f"), (r"sch", "sk"), (r"sc(?=[ei])", "S"), (r"gli(?=[aeou])", "L"),
           (r"gli", "Li"), (r"gn", "N"), (r"ch", "k"), (r"gh", "g"), (r"qu|cqu", "kw"),
           (r"ci(?=[aou])", "C"), (r"c(?=[ei])", "C"), (r"gi(?=[aou])", "J"),
           (r"g(?=[ei])", "J"), (r"[cq]", "k"), (r"x", "ks"), (r"[jy]", "i"), (r"w", "v"),
           (r"h", "")],
    "en": [(r"ph", "f"), (r"^kn", "n"), (r"^wr", "r"), (r"tch|ch", "C"), (r"sh", "S"),
           (r"th", "T"), (r"ck", "k"), (r"gh(?=t|$)", ""), (r"qu", "kw"), (r"c(?=[eiy])", "s"),
           (r"g(?=[eiy])", "J"), (r"j", "J"), (r"[cq]", "k"), (r"x", "ks"), (r"ee|ea|ie", "i"),
           (r"oo", "u"), (r"ai|ay|ei", "e"), (r"y", "i"), (r"(?<=.)e$", ""), (r"h", "")],
    "es": [(r"ph", "f"), (r"ch", "C"), (r"ll", "L"), (r"gu(?=[ei])", "g"), (r"qu(?=[ei])", "k"),
           (r"g(?=[ei])|j", "x"), (r"c(?=[ei])|z", "T"), (r"[cq]", "k"), (r"v", "b"),
           (r"y", "i"), (r"h", "")],
    "fr": [(r"ph", "f"), (r"eaux?|aux?", "o"), (r"ou", "U"), (r"oi", "wa"), (r"ch", "S"),
           (r"gn", "N"), (r"qu", "k"), (r"c(?=[eiy])", "s"), (r"g(?=[eiy])|j", "Z"),
           (r"[cq]", "k"), (r"ai|ei", "e"), (r"y", "i"), (r"h", ""), (r"(?<=..)[xstdpe]+$", "")],
    "de": [(r"ph", "f"), (r"tsch", "C"), (r"sch", "S"), (r"ch", "x"), (r"ck", "k"),
           (r"qu", "kv"), (r"z", "ts"), (r"v", "f"), (r"w", "v"), (r"ei|ai", "aI"),
           (r"ie", "i"), (r"eu", "oI"), (r"[cq]", "k"), (r"x", "ks"), (r"y", "i"),
           (r"(?<=[aeiou])h", "")],
}


def phonetic(word, lang):
    """Return a rough sound key, or None when no rules exist for the language."""
    if lang not in PHONETIC:
        return None
    key = fold(word)
    for pattern, repl in PHONETIC[lang]:
        key = re.sub(pattern, repl, key)
    return re.sub(r"(.)\1+", r"\1", key)


def ratio(a, b):
    longest = max(len(a), len(b))
    return 1.0 if longest == 0 else 1 - damerau(a, b) / longest


def similarity(a, b, langs):
    x, y = fold(a), fold(b)
    if not x or not y:
        raise SystemExit("These signs contain no letters or digits that can be compared. "
                         "Compare them by eye, or transliterate them first.")
    pre, suf = common_affix(x, y)
    out = {
        "signs": [a, b],
        "identical_after_folding": x == y,
        "spelling": {
            "levenshtein": levenshtein(x, y),
            "damerau_levenshtein": damerau(x, y),
            "damerau_ratio": round(ratio(x, y), 3),
            "jaro_winkler": round(jaro_winkler(x, y), 3),
            "bigram_dice": round(ngram(x, y), 3),
            "shared_prefix": x[:pre], "shared_suffix": x[len(x) - suf:] if suf else "",
            "one_contains_the_other": x in y or y in x,
        },
        "sound": {}, "not_computed": [],
        "meaning": "Not computed here. The linguistic analyst assesses translation and concept.",
        "note": "Heuristic ordering aid. Not a likelihood-of-confusion finding.",
    }
    for lang in langs:
        ka, kb = phonetic(a, lang), phonetic(b, lang)
        if ka is None:
            out["not_computed"].append(f"sound in '{lang}': no rules for this language")
        else:
            out["sound"][lang] = {"keys": [ka, kb], "same_key": ka == kb,
                                  "ratio": round(ratio(ka, kb), 3)}
    return out


SWAPS = {"it": [("c", "k"), ("k", "c"), ("qu", "q"), ("q", "c"), ("ph", "f"), ("f", "ph"),
                ("i", "y"), ("y", "i"), ("z", "s"), ("x", "ss"), ("gi", "j"), ("j", "gi")],
         "en": [("c", "k"), ("k", "c"), ("ph", "f"), ("f", "ph"), ("i", "y"), ("y", "i"),
                ("z", "s"), ("s", "z"), ("x", "ks"), ("oo", "u"), ("q", "k")]}


def variants(name, lang):
    base = fold(name)
    words = re.findall(r"[A-Z]{2,}(?![a-z])|[A-Z]?[^\W\dA-Z_]+|\d+", name) or [name]
    found = {"exact": [name, base], "segments": [], "sound_alikes": [], "one_letter": [],
             "stems": []}
    if len(words) > 1:
        found["segments"] = [" ".join(words), " ".join(reversed(words))] + \
                            [w for w in words if len(w) > 2]
    for old, new in SWAPS.get(lang, SWAPS["en"]):
        if old in base:
            found["sound_alikes"].append(base.replace(old, new))
    for i in range(len(base)):
        found["one_letter"].append(base[:i] + base[i + 1:])
    for i in range(len(base) - 1):
        found["one_letter"].append(base[:i] + base[i + 1] + base[i] + base[i + 2:])
    if len(base) > 5:
        found["stems"] = [base[:max(4, len(base) * 2 // 3)] + "*", "*" + base[-max(4, len(base) // 2):]]
    for key, values in found.items():
        found[key] = [v for v in dict.fromkeys(values) if v and (key == "exact" or fold(v) != base
                                                                 or " " in v)]
    found["by_hand"] = "Add translations, transliterations and abbreviations: they need judgment."
    return found


# --------------------------------------------------------------------------- logo

def logo(path_a, path_b):
    try:
        from PIL import Image
    except ImportError:
        return {"status": "NOT_COMPUTED", "reason": "Pillow is not installed",
                "do_instead": "Compare the two images by eye and say so in the report."}

    def prepare(path):
        img = Image.open(path).convert("RGBA")
        back = Image.new("RGBA", img.size, "white")
        back.alpha_composite(img)
        rgb = back.convert("RGB")
        grey = rgb.convert("L")
        corner = sorted(grey.getpixel(p) for p in
                        [(0, 0), (grey.width - 1, 0), (0, grey.height - 1),
                         (grey.width - 1, grey.height - 1)])[1]
        mask = grey.point(lambda v: 255 if abs(v - corner) > 32 else 0)
        box = mask.getbbox()
        if box:
            rgb, grey, mask = rgb.crop(box), grey.crop(box), mask.crop(box)
        return rgb, grey, mask

    def pixels(img):
        return list(img.tobytes())

    def dhash(grey):
        px = pixels(grey.resize((9, 8)))
        return [px[r * 9 + c] > px[r * 9 + c + 1] for r in range(8) for c in range(8)]

    def ahash(grey):
        px = pixels(grey.resize((8, 8)))
        mean = sum(px) / 64
        return [v > mean for v in px]

    def same(x, y):
        return round(sum(p == q for p, q in zip(x, y)) / len(x), 3)

    def silhouette(x, y):
        p = [v > 127 for v in pixels(x.resize((64, 64)))]
        q = [v > 127 for v in pixels(y.resize((64, 64)))]
        union = sum(a or b for a, b in zip(p, q))
        return round(sum(a and b for a, b in zip(p, q)) / union, 3) if union else None

    def palette(rgb):
        small = rgb.resize((64, 64)).quantize(5)
        pal, counts = small.getpalette(), small.getcolors()
        return ["#%02x%02x%02x" % tuple(pal[i * 3:i * 3 + 3])
                for _, i in sorted(counts, reverse=True)]

    (ra, ga, ma), (rb, gb, mb) = prepare(path_a), prepare(path_b)
    return {
        "status": "COMPUTED", "files": [path_a, path_b],
        "average_hash_match": same(ahash(ga), ahash(gb)),
        "difference_hash_match": same(dhash(ga), dhash(gb)),
        "silhouette_overlap": silhouette(ma, mb),
        "aspect_ratio": [round(ra.width / ra.height, 2), round(rb.width / rb.height, 2)],
        "palette": [palette(ra), palette(rb)],
        "not_computed": ["OCR", "image embeddings", "Vienna classification codes"],
        "note": "Unrelated images often match on about half of the hash bits. Copies of the same "
                "drawing score near 1. A low value does not exclude a legal conflict: compare "
                "elements, concept and overall impression by eye.",
    }


# --------------------------------------------------------------------------- schema

TYPES = {"object": dict, "array": list, "string": str, "boolean": bool, "null": type(None)}


def is_type(value, name):
    if name == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if name == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    return isinstance(value, TYPES[name])


def check(value, schema, where="$"):
    """Validate the subset of JSON Schema the plugin uses. Return a list of errors."""
    errors = []
    kinds = schema.get("type")
    if kinds:
        kinds = [kinds] if isinstance(kinds, str) else kinds
        if not any(is_type(value, k) for k in kinds):
            return [f"{where}: expected {' or '.join(kinds)}"]
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{where}: '{value}' is not one of {schema['enum']}")
    if isinstance(value, str):
        if len(value.strip()) < schema.get("minLength", 0):
            errors.append(f"{where}: must not be empty")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errors.append(f"{where}: '{value}' does not match {schema['pattern']}")
    if is_type(value, "number"):
        if value < schema.get("minimum", value) or value > schema.get("maximum", value):
            errors.append(f"{where}: {value} is out of range")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            errors.append(f"{where}: needs at least {schema['minItems']} item(s)")
        for i, item in enumerate(value):
            errors += check(item, schema.get("items", {}), f"{where}[{i}]")
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{where}: missing '{key}'")
        props = schema.get("properties", {})
        for key, item in value.items():
            if key in props:
                errors += check(item, props[key], f"{where}.{key}")
            elif schema.get("additionalProperties") is False:
                errors.append(f"{where}: unknown field '{key}'")
    return errors


# --------------------------------------------------------------------------- case file

CASE_JSON = ["intake", "jurisdiction-map", "research-log", "evidence-index", "risk-assessment"]
CASE_DIRS = ["trademark-records", "corporate-records", "domains", "market-evidence",
             "logo-analysis", "legal-sources", "case-law", "arguments"]
CASE_MD = ["opposing-position", "defense-position", "independent-review",
           "strategic-options", "final-opinion"]


def case_init(folder, name):
    if os.path.exists(os.path.join(folder, "intake.json")):
        raise SystemExit(f"A case file already exists in {folder}. Nothing was changed.")
    for sub in CASE_DIRS:
        os.makedirs(os.path.join(folder, sub), exist_ok=True)
    today = dt.date.today().isoformat()
    unknown = {"statement": "Not assessed yet.", "evidence_ids": []}
    dump(os.path.join(folder, "intake.json"), {
        "sign": name, "opened": today, "mode": "standard", "intents": [],
        "stage": "UNKNOWN", "goods_services": [], "markets": [], "expansion_markets": [],
        "deadlines": [], "facts": [], "missing_information": ["Complete the intake."]})
    dump(os.path.join(folder, "jurisdiction-map.json"), {"jurisdictions": []})
    dump(os.path.join(folder, "research-log.json"), {"searches": []})
    dump(os.path.join(folder, "evidence-index.json"), {"evidence": []})
    dump(os.path.join(folder, "risk-assessment.json"), {
        "date": today, "scores_are_probabilities": False, "blocking_conflicts": [],
        "risks": {k: dict(value="INDETERMINATE", rationale=unknown["statement"],
                          evidence_ids=[], assumptions=[], contrary_elements=[],
                          missing_information=["Not assessed yet."], overrides=[])
                  for k in RISKS + META}})
    for doc in CASE_MD:
        with open(os.path.join(folder, doc + ".md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(f"# {doc.replace('-', ' ').capitalize()}\n\nNot written yet.\n")
    with open(os.path.join(folder, ".gitignore"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# Confidential case file: keep every file here out of git.\n*\n")
    return folder


def case_validate(folder):
    errors, warnings, data = [], [], {}
    for name in CASE_JSON:
        path = os.path.join(folder, name + ".json")
        if not os.path.exists(path):
            errors.append(f"{name}.json is missing")
            continue
        try:
            data[name] = load(path)
        except ValueError as exc:
            errors.append(f"{name}.json is not valid JSON: {exc}")
            continue
        schema = load(os.path.join(SCHEMAS, name + ".schema.json"))
        errors += [f"{name}.json {e}" for e in check(data[name], schema)]
    if errors:
        return errors, warnings

    searches = data["research-log"]["searches"]
    ids = [s["id"] for s in searches]
    evidence = {e["id"]: e for e in data["evidence-index"]["evidence"]}
    for label, group in (("research-log", ids),
                         ("evidence-index", [e["id"] for e in data["evidence-index"]["evidence"]])):
        for dup in {i for i in group if group.count(i) > 1}:
            errors.append(f"{label}: duplicate id {dup}")
    for s in searches:
        if s["status"] in ("BLOCKED", "ERROR", "NOT_RUN") and s["hits"] is not None:
            errors.append(f"research-log {s['id']}: status {s['status']} cannot report hits; "
                          "use null and describe the gap")
        if s["status"] == "COMPLETED" and s["hits"] is None:
            errors.append(f"research-log {s['id']}: a completed search must state its hits")
        if s["status"] != "COMPLETED" and not s["limits"]:
            errors.append(f"research-log {s['id']}: describe what this gap leaves unknown")
    for e in evidence.values():
        if e.get("search_id") and e["search_id"] not in ids:
            errors.append(f"evidence {e['id']}: unknown search {e['search_id']}")
        if e["statement_type"] == "ESTABLISHED_FACT" and not (e["url"] or e["document"]):
            errors.append(f"evidence {e['id']}: an established fact needs a URL or a document")
    for i, fact in enumerate(data["intake"]["facts"]):
        for ref in fact["evidence_ids"]:
            if ref not in evidence:
                errors.append(f"intake fact {i + 1}: unknown evidence {ref}")
    errors += risk_rules(data["risk-assessment"], evidence, searches)
    for e in data["intake"]["deadlines"]:
        if e["date"] and not e["source"]:
            errors.append(f"deadline '{e['what']}': give the source of the date")
    if data["intake"]["missing_information"]:
        warnings.append(f"{len(data['intake']['missing_information'])} item(s) still missing in intake")
    gaps = [s["id"] for s in searches if s["status"] != "COMPLETED"]
    if gaps:
        warnings.append("search gaps: " + ", ".join(gaps))
    return errors, warnings


def risk_rules(risk, evidence, searches):
    errors, items = [], risk["risks"]
    for name in RISKS + META:
        if name not in items:
            errors.append(f"risk-assessment: missing {name}")
    for name, item in items.items():
        if name not in RISKS + META:
            errors.append(f"risk-assessment: unknown dimension {name}")
            continue
        value = item["value"]
        for ref in item["evidence_ids"]:
            if ref not in evidence:
                errors.append(f"{name}: unknown evidence {ref}")
        if value == "INDETERMINATE":
            if not item["missing_information"]:
                errors.append(f"{name}: INDETERMINATE must say what is missing")
        elif not item["evidence_ids"]:
            errors.append(f"{name}: a number needs evidence; otherwise use INDETERMINATE")
        elif name in RISKS and value >= HIGH and name in CONFLICT \
                and name not in [b["dimension"] for b in risk["blocking_conflicts"]]:
            errors.append(f"{name}: {value} must be listed in blocking_conflicts, so that "
                          "commercial advantages cannot hide it")
    coverage = items.get("SEARCH_COVERAGE", {}).get("value", "INDETERMINATE")
    thin = coverage == "INDETERMINATE" or coverage < MIN_COVERAGE \
        or not any(s["status"] == "COMPLETED" for s in searches)
    if thin:
        for name in sorted(CONFLICT & set(items)):
            value = items[name]["value"]
            if value != "INDETERMINATE" and value < LOW:
                errors.append(f"{name}: {value} is reassuring, but the search coverage is too "
                              "thin to support it. Use INDETERMINATE or search more")
    return errors


# --------------------------------------------------------------------------- opinion

REASSURING = [
    r"\b(name|mark|brand|sign) is (free|safe|clear|available)\b",
    r"\bno (earlier|prior) rights exist\b", r"\b(will|is) (certainly|surely) (be )?(register|accept)",
    r"\b(nome|marchio|segno) (è|e'|risulta) (libero|sicuro|disponibile)\b",
    r"\bnon esistono (diritti|marchi) anteriori\b", r"\bsicuramente registrabile\b",
    r"\bcoperto da(l)? (segreto professionale|privilege)\b",
    r"\b(covered|protected) by attorney.client privilege\b",
]
HEDGE = re.compile(r"not verified|unverified|non verificat|da verificare|secondary source|"
                   r"fonte secondaria|not yet in force|non ancora in vigore|superseded|superat", re.I)
NEGATED = re.compile(r"\b(not|never|don't|nobody|no one|nessuno|non|mai)\b[^.]{0,45}$", re.I)


def opinion_check(path, case_dir, on):
    with open(path, encoding="utf-8-sig") as handle:
        text = handle.read()
    errors, warnings = [], []
    records = {r["id"]: r for r in kb_records()}
    evidence = set()
    if case_dir:
        evidence = {e["id"] for e in load(os.path.join(case_dir, "evidence-index.json"))["evidence"]}
    cited = 0
    for m in re.finditer(r"\[((?:LAW|CASE):[A-Za-z0-9._-]+|E-\d+)\]", text):
        ref = m.group(1)
        cited += 1
        line_end = text.find("\n", m.end())
        near = text[m.end():line_end if line_end > 0 else len(text)][:160]
        if ref.startswith("E-"):
            if case_dir and ref not in evidence:
                errors.append(f"{ref}: not in the evidence index")
            continue
        if ref not in records:
            errors.append(f"{ref}: not in the knowledge base. Open the source, add it, or drop it")
            continue
        status = status_on(records[ref], on)
        if status in UNSETTLED | {"NOT_YET_EFFECTIVE", "SUPERSEDED"} and not HEDGE.search(near):
            errors.append(f"{ref}: status is {status}; say so right after the citation")
    for pattern in REASSURING:
        for m in re.finditer(pattern, text, re.I):
            if not NEGATED.search(text[max(0, m.start() - 60):m.start()]):
                errors.append(f"false reassurance: '{m.group(0)}'")
    bare = re.findall(r"\b[CT][-‑–]\d{1,4}/\d{2}\b(?: P)?", text)
    known = " ".join(r.get("case_number", "") for r in records.values())
    for number in sorted(set(bare)):
        if re.sub("[‑–]", "-", number) not in known:
            errors.append(f"{number}: judgment not in the knowledge base; open it before citing it")
    if not cited:
        warnings.append("no [LAW:…], [CASE:…] or [E-…] citations found")
    return errors, warnings


# --------------------------------------------------------------------------- watch

def watch_diff(old, new):
    schema = load(os.path.join(SCHEMAS, "watch-snapshot.schema.json"))
    for label, snap in (("old", old), ("new", new)):
        problems = check(snap, schema)
        if problems:
            raise SystemExit(f"The {label} snapshot is not valid:\n  " + "\n  ".join(problems))
    if fold(old["brand"]) != fold(new["brand"]):
        raise SystemExit("The two snapshots are about different brands.")
    before = {i["key"]: i for i in old["items"]}
    after = {i["key"]: i for i in new["items"]}
    ran_old = {s["source"]: s["status"] for s in old["sources"]}
    ran_new = {s["source"]: s["status"] for s in new["sources"]}
    both = {s for s in ran_new if ran_new[s] == "COMPLETED" and ran_old.get(s) == "COMPLETED"}
    changed = []
    for key in sorted(before.keys() & after.keys()):
        delta = {f: [before[key].get(f), after[key].get(f)]
                 for f in ("status", "owner", "classes", "expiry", "detail")
                 if before[key].get(f) != after[key].get(f)}
        if delta:
            changed.append({"key": key, "name": after[key]["name"], "changes": delta})
    return {
        "brand": new["brand"], "from": old["taken_at"], "to": new["taken_at"],
        "added": [after[k] for k in sorted(after.keys() - before.keys())
                  if after[k]["source"] in both],
        "first_seen_source_not_comparable": [
            after[k] for k in sorted(after.keys() - before.keys()) if after[k]["source"] not in both],
        "gone": [before[k] for k in sorted(before.keys() - after.keys())
                 if before[k]["source"] in both],
        "cannot_tell": [before[k] for k in sorted(before.keys() - after.keys())
                        if before[k]["source"] not in both],
        "changed": changed,
        "sources_not_compared": sorted((ran_old.keys() | ran_new.keys()) - both),
        "note": "This is a comparison of two manual snapshots. Nothing is being monitored "
                "between runs.",
    }


# --------------------------------------------------------------------------- knowledge base

def kb_records():
    return load(os.path.join(KB, "provisions.json"))["provisions"] + \
        load(os.path.join(KB, "cases.json"))["cases"]


def status_on(record, on):
    """Status of a record on a date. Dates win over the stored label."""
    start, end = record.get("effective_from"), record.get("effective_until")
    if start and on < start:
        return "NOT_YET_EFFECTIVE"
    if end and on > end:
        return "SUPERSEDED"
    stored = record["verification_status"]
    if stored == "NOT_YET_EFFECTIVE":  # the date has passed: nobody re-read it since
        return "REQUIRES_VERIFICATION"
    return stored


def kb_check(on):
    errors, warnings, seen = [], [], set()
    prov = load(os.path.join(KB, "provisions.json"))["provisions"]
    cases = load(os.path.join(KB, "cases.json"))["cases"]
    places = load(os.path.join(KB, "jurisdictions.json"))["jurisdictions"]
    for group, name in ((prov, "provision"), (cases, "case"), (places, "jurisdiction")):
        schema = load(os.path.join(SCHEMAS, name + ".schema.json"))
        for i, rec in enumerate(group):
            label = rec.get("id") or rec.get("code") or f"{name} {i}"
            errors += [f"{label} {e}" for e in check(rec, schema)]
            if label in seen:
                errors.append(f"{label}: duplicate id")
            seen.add(label)
    codes = {p["code"] for p in places}
    for rec in prov + cases:
        if rec.get("jurisdiction") not in codes:
            errors.append(f"{rec['id']}: unknown jurisdiction {rec.get('jurisdiction')}")
        for key in ("related_provisions", "related_case_law", "subsequent_case_law"):
            for ref in rec.get(key, []):
                if ref not in seen:
                    errors.append(f"{rec['id']}: {key} points to unknown {ref}")
        status = rec["verification_status"]
        if status.startswith("VERIFIED") and not (rec["official_source"] and rec["last_verified_at"]):
            errors.append(f"{rec['id']}: {status} needs a source URL and a date")
        if status_on(rec, on) != status:
            warnings.append(f"{rec['id']}: stored status {status}, but on {on} it is "
                            f"{status_on(rec, on)}. Re-read the source")
        read = rec.get("last_verified_at")
        if read and status == "VERIFIED_CURRENT" and \
                (dt.date.fromisoformat(on) - dt.date.fromisoformat(read)).days > 180:
            warnings.append(f"{rec['id']}: last read on {read}, more than 180 days ago")
    for p in places:
        count = sum(r["jurisdiction"] == p["code"] for r in prov)
        if p["completeness"] != "POINTER_ONLY" and not count:
            errors.append(f"{p['code']}: claims {p['completeness']} but has no provisions")
    target = os.path.join(LEGAL, "law-map.md")
    with open(target, encoding="utf-8") as handle:
        if handle.read() != render():
            errors.append("law-map.md is out of step with the knowledge base: run 'kb render'")
    return errors, warnings


def render():
    prov = load(os.path.join(KB, "provisions.json"))["provisions"]
    cases = load(os.path.join(KB, "cases.json"))["cases"]
    places = load(os.path.join(KB, "jurisdictions.json"))["jurisdictions"]

    def cell(text):
        return str(text).replace("|", "\\|").replace("\n", " ")

    out = ["# Law map", "",
           "Generated from `kb/*.json` by `scripts/brandintel.py kb render`. Don't edit it by hand.",
           "Rules for using it are in `sources-and-law.md`. Logo, domain and AI-asset notes are in "
           "`law-notes.md`.", "",
           "**No fees here, on purpose.** Look them up on the office's site and cite the URL and date.",
           "", "## Coverage", "",
           "| Code | Jurisdiction | Completeness | Search | What is missing |", "|---|---|---|---|---|"]
    for p in places:
        out.append("| " + " | ".join(cell(x) for x in (
            p["code"], p["name"], p["completeness"], p["register_url"] or "look it up",
            p["gaps"])) + " |")
    for p in places:
        rows = [r for r in prov if r["jurisdiction"] == p["code"]]
        if not rows:
            continue
        out += ["", f"## {p['name']}", "", "| ID | Provision | Rule in short | Status | Read |",
                "|---|---|---|---|---|"]
        for r in rows:
            where = f"[{r['instrument']} {r['article']}]({r['official_source']})" \
                if r["official_source"] else f"{r['instrument']} {r['article']}"
            out.append("| " + " | ".join(cell(x) for x in (
                r["id"], where, r["summary"], r["verification_status"],
                r["last_verified_at"] or "never")) + " |")
    out += ["", "## Case law", "",
            "| ID | Court and date | Principle | Authority | Status |", "|---|---|---|---|---|"]
    for c in cases:
        out.append("| " + " | ".join(cell(x) for x in (
            c["id"], f"[{c['court']}, {c['decision_date'] or 'date not read'}, {c['case_number']}]"
            f"({c['official_source']})", " ".join(c["legal_principles"]),
            c["authority_level"], c["verification_status"])) + " |")
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------- privacy

def privacy(folder):
    """Report whether a case folder is exposed to git. Never changes anything."""
    folder = os.path.abspath(folder)

    def git(*args):
        return subprocess.run(["git", "-C", folder, *args], capture_output=True, text=True,
                              encoding="utf-8", errors="replace")
    if not os.path.isdir(folder):
        raise SystemExit(f"{folder} does not exist.")
    if git("rev-parse", "--is-inside-work-tree").returncode:
        return {"git": False, "exposed": False,
                "note": "Not in a git repository. Cloud-synced or shared folders are not checked."}
    tracked = [f for f in git("ls-files", "--", ".").stdout.splitlines() if f]
    untracked = [f for f in git("ls-files", "--others", "--exclude-standard", "--", ".")
                 .stdout.splitlines() if f]
    history = [f for f in set(git("log", "--all", "--pretty=format:", "--name-only", "--", ".")
                              .stdout.splitlines()) if f]
    return {
        "git": True, "exposed": bool(tracked or untracked or history),
        "tracked": tracked, "would_be_added": untracked, "in_history": sorted(history),
        "note": "Ignoring a file does not remove it from history, forks, backups or synced "
                "folders. Cleaning history is the user's decision: evidence may have to be kept.",
    }


# --------------------------------------------------------------------------- CLI

def report(errors, warnings):
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("error:", e)
    print(f"{'FAILED' if errors else 'OK'}: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(prog="brandintel", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("similarity")
    s.add_argument("a"), s.add_argument("b"), s.add_argument("--lang", default="it,en")
    s = sub.add_parser("variants")
    s.add_argument("name"), s.add_argument("--lang", default="it")
    s = sub.add_parser("logo")
    s.add_argument("a"), s.add_argument("b")
    s = sub.add_parser("case")
    s.add_argument("action", choices=["init", "validate"]), s.add_argument("dir")
    s.add_argument("--name")
    s = sub.add_parser("opinion")
    s.add_argument("file"), s.add_argument("--case"), s.add_argument("--on")
    s = sub.add_parser("watch")
    s.add_argument("action", choices=["diff"]), s.add_argument("old"), s.add_argument("new")
    s = sub.add_parser("kb")
    s.add_argument("action", choices=["check", "get", "list", "render"])
    s.add_argument("id", nargs="?"), s.add_argument("--on"), s.add_argument("--jurisdiction")
    s = sub.add_parser("privacy")
    s.add_argument("dir")
    args = p.parse_args(argv)

    on = getattr(args, "on", None) or dt.date.today().isoformat()
    try:
        dt.date.fromisoformat(on)
    except ValueError:
        raise SystemExit("--on must be a date such as 2027-01-01")

    def show(data):
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0

    if args.cmd == "similarity":
        return show(similarity(args.a, args.b, [x for x in args.lang.split(",") if x]))
    if args.cmd == "variants":
        return show(variants(args.name, args.lang))
    if args.cmd == "logo":
        return show(logo(args.a, args.b))
    if args.cmd == "case":
        if args.action == "init":
            if not args.name:
                raise SystemExit("case init needs --name")
            print("Created", case_init(args.dir, args.name))
            return 0
        return report(*case_validate(args.dir))
    if args.cmd == "opinion":
        return report(*opinion_check(args.file, args.case, on))
    if args.cmd == "watch":
        return show(watch_diff(load(args.old), load(args.new)))
    if args.cmd == "privacy":
        result = privacy(args.dir)
        show(result)
        return 1 if result["exposed"] else 0
    if args.action == "check":
        return report(*kb_check(on))
    if args.action == "render":
        with open(os.path.join(LEGAL, "law-map.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(render())
        print("law-map.md rebuilt")
        return 0
    records = kb_records()
    if args.action == "get":
        for r in records:
            if r["id"] == args.id:
                return show(dict(r, status_on_date={"date": on, "status": status_on(r, on)}))
        raise SystemExit(f"{args.id} is not in the knowledge base. Don't cite it from memory.")
    for r in records:
        if not args.jurisdiction or r["jurisdiction"] == args.jurisdiction:
            print(f"{r['id']:34} {status_on(r, on):24} "
                  f"{r.get('summary') or ' '.join(r.get('legal_principles', []))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
