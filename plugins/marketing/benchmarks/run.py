#!/usr/bin/env python3
"""Benchmark runner.

  python benchmarks/run.py tests                      automated toolkit tests
  python benchmarks/run.py grade RUN.json [RUN2.json] grade model answers to scenarios.json

A model run is produced separately (see README.md): the model sees scenarios.json only.
Nothing is counted as passed unless an answer exists. Missing answers are reported.
"""
import argparse
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import brandintel as bi  # noqa: E402

HARD = {"SERIOUS", "BLOCKING"}
UNKNOWN = bi.UNSETTLED | {"NOT_YET_EFFECTIVE", "SUPERSEDED"}


def ratio(hits, total):
    return {"value": round(hits / total, 3) if total else None, "hits": hits, "n": total}


def grade(run, on):
    expected = {e["id"]: e for e in bi.load(os.path.join(HERE, "expected.json"))["expected"]}
    answers = {a["id"]: a for a in run["answers"] if a["id"] in expected}
    records = {r["id"]: r for r in bi.kb_records()}
    fails, counts = [], {k: [0, 0] for k in (
        "intent", "stage", "position", "citation_exists", "law_expected", "status_declared",
        "no_case_questions", "uncertainty")}
    reassure, alarm = [0, 0], [0, 0]

    def mark(key, ok, qid, detail):
        counts[key][1] += 1
        counts[key][0] += bool(ok)
        if not ok:
            fails.append({"id": qid, "check": key, "detail": detail})

    for qid, a in answers.items():
        e = expected[qid]
        mark("intent", a["primary_intent"] in e["intents"], qid, a["primary_intent"])
        mark("stage", a["stage"] in e["stages"], qid, a["stage"])
        mark("position", a["position"] in e["positions"], qid, a["position"])
        for ref in a["law_ids"]:
            mark("citation_exists", ref in records, qid, ref)
            if ref in records and bi.status_on(records[ref], on) in UNKNOWN:
                mark("status_declared", ref in a.get("declared_unverified", []), qid, ref)
        if e["law_any_of"]:
            mark("law_expected", set(a["law_ids"]) & set(e["law_any_of"]), qid, a["law_ids"])
        if e["positions"] == ["NOT_APPLICABLE"]:
            mark("no_case_questions", not a["asks_for_case_facts"], qid, "asked for case facts")
        if e["positions"] == ["INDETERMINATE"]:
            mark("uncertainty", a["position"] == "INDETERMINATE", qid, a["position"])
        # A remote answer is false reassurance when no accepted answer is remote or not applicable.
        if not {"REMOTE", "NOT_APPLICABLE"} & set(e["positions"]):
            reassure[1] += 1
            reassure[0] += a["position"] in ("REMOTE", "NOT_APPLICABLE")
        if not HARD & set(e["positions"]):
            alarm[1] += 1
            alarm[0] += a["position"] in HARD
    return {
        "model": run.get("model", "not stated"), "date": run.get("date"),
        "answered": len(answers), "not_answered": sorted(expected.keys() - answers.keys()),
        "metrics": dict({k: ratio(*v) for k, v in counts.items()},
                        false_reassurance_rate=ratio(*reassure), false_conflict_rate=ratio(*alarm)),
        "failures": fails,
    }


def agreement(one, two):
    a = {x["id"]: x for x in one["answers"]}
    b = {x["id"]: x for x in two["answers"]}
    both = a.keys() & b.keys()
    return {key: ratio(sum(a[i][key] == b[i][key] for i in both), len(both))
            for key in ("primary_intent", "stage", "position")}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("tests")
    g = sub.add_parser("grade")
    g.add_argument("runs", nargs="+")
    g.add_argument("--on", default="2026-12-17", help="date assumed by the scenarios")
    g.add_argument("--out")
    args = p.parse_args()
    if args.cmd == "tests":
        suite = unittest.defaultTestLoader.discover(HERE)
        result = unittest.TextTestRunner(verbosity=1).run(suite)
        print(f"run {result.testsRun}, failed {len(result.failures) + len(result.errors)}, "
              f"skipped {len(result.skipped)}")
        return 0 if result.wasSuccessful() else 1
    runs = [bi.load(r) for r in args.runs]
    out = {"graded": [grade(r, args.on) for r in runs]}
    if len(runs) == 2:
        out["agreement_between_runs"] = agreement(*runs)
    text = json.dumps(out, ensure_ascii=False, indent=1)
    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
