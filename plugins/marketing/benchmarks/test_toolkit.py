"""Automated tests for scripts/brandintel.py. All signs and cases are invented.

Run: python -m unittest discover -s benchmarks -v   (from the plugin folder)
"""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import brandintel as bi  # noqa: E402


class Metrics(unittest.TestCase):
    def test_known_distances(self):
        self.assertEqual(bi.levenshtein("kitten", "sitting"), 3)
        self.assertEqual(bi.levenshtein("ab", "ba"), 2)
        self.assertEqual(bi.damerau("ab", "ba"), 1)
        self.assertAlmostEqual(bi.jaro_winkler("martha", "marhta"), 0.9611, places=3)
        self.assertAlmostEqual(bi.jaro_winkler("dixon", "dicksonx"), 0.8133, places=3)

    def test_identity_ignores_case_space_accent(self):
        self.assertTrue(bi.similarity("Vélo Bar", "VELOBAR", ["it"])["identical_after_folding"])

    def test_phonetic_only_b10_b11(self):
        self.assertTrue(bi.similarity("QUORIVO", "CUORIVO", ["it"])["sound"]["it"]["ratio"] >= 0.8)
        self.assertTrue(bi.similarity("PHYLDA", "FILDA", ["it"])["sound"]["it"]["same_key"])

    def test_different_words_stay_apart(self):
        out = bi.similarity("NARVESTO", "PILQUET", ["it"])
        self.assertLess(out["spelling"]["damerau_ratio"], 0.4)

    def test_unknown_language_is_not_computed(self):
        out = bi.similarity("Felda", "Felta", ["ja"])
        self.assertEqual(out["sound"], {})
        self.assertTrue(out["not_computed"])

    def test_non_latin_signs(self):
        self.assertFalse(bi.similarity("山田", "田中", ["it"])["identical_after_folding"])
        with self.assertRaises(SystemExit):
            bi.similarity("!!!", "???", ["it"])

    def test_variants(self):
        out = bi.variants("SolVento", "it")
        self.assertIn("Sol Vento", out["segments"])
        self.assertIn("olvento", out["one_letter"])
        self.assertNotIn("solvento", out["one_letter"])


class Logo(unittest.TestCase):
    def setUp(self):
        try:
            from PIL import Image, ImageDraw
        except ImportError:
            self.skipTest("Pillow not installed")
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir, ignore_errors=True)

        def draw(name, shape, colour, size=200, offset=0):
            img = Image.new("RGB", (size, size), "white")
            d = ImageDraw.Draw(img)
            box = [size * .2 + offset, size * .2, size * .8 + offset, size * .8]
            if shape == "ring":
                d.ellipse(box, outline=colour, width=size // 8)
            else:
                d.polygon([(size * .5, size * .1), (size * .9, size * .9), (size * .1, size * .9)],
                          fill=colour)
            path = os.path.join(self.dir, name)
            img.save(path)
            return path
        self.draw = draw

    def test_recoloured_moved_resized_copy(self):
        out = bi.logo(self.draw("a.png", "ring", "navy"),
                      self.draw("b.png", "ring", "darkred", 400, 20))
        self.assertGreater(out["silhouette_overlap"], 0.9)

    def test_different_shape(self):
        out = bi.logo(self.draw("a.png", "ring", "navy"), self.draw("c.png", "triangle", "navy"))
        self.assertLess(out["silhouette_overlap"], 0.7)
        self.assertIn("OCR", out["not_computed"])


class KnowledgeBase(unittest.TestCase):
    def rec(self, rid):
        return next(r for r in bi.kb_records() if r["id"] == rid)

    def test_integrity(self):
        errors, _ = bi.kb_check("2026-12-17")
        self.assertEqual(errors, [])

    def test_law_not_yet_in_force_b49(self):
        china = self.rec("LAW:CN-TML-2026")
        self.assertEqual(bi.status_on(china, "2026-12-31"), "NOT_YET_EFFECTIVE")
        self.assertEqual(bi.status_on(china, "2027-01-01"), "REQUIRES_VERIFICATION")
        self.assertEqual(bi.status_on(self.rec("LAW:CN-TML-2019"), "2027-01-01"), "SUPERSEDED")

    def test_phased_design_reform_b50(self):
        first, second = self.rec("LAW:EU-DESIGN-2024-2822"), self.rec("LAW:EU-DESIGN-2024-2822-B")
        self.assertEqual(bi.status_on(first, "2026-06-15"), "VERIFIED_CURRENT")
        self.assertEqual(bi.status_on(second, "2026-06-15"), "NOT_YET_EFFECTIVE")
        self.assertEqual(bi.status_on(second, "2026-07-01"), "VERIFIED_CURRENT")

    def test_old_reading_is_flagged(self):
        _, warnings = bi.kb_check("2027-12-01")
        self.assertTrue(any("more than 180 days" in w for w in warnings))

    def test_pointer_only_countries_have_no_current_rule(self):
        places = bi.load(os.path.join(bi.KB, "jurisdictions.json"))["jurisdictions"]
        pointer = {p["code"] for p in places if p["completeness"] == "POINTER_ONLY"}
        current = {r["jurisdiction"] for r in bi.kb_records()
                   if r["verification_status"] == "VERIFIED_CURRENT"}
        self.assertFalse(pointer & current)

    def test_scenarios_and_expected_match(self):
        a = [s["id"] for s in bi.load(os.path.join(HERE, "scenarios.json"))["scenarios"]]
        expected = bi.load(os.path.join(HERE, "expected.json"))["expected"]
        known = {r["id"] for r in bi.kb_records()}
        self.assertEqual(a, [e["id"] for e in expected])
        self.assertGreaterEqual(len(a), 50)
        for e in expected:
            self.assertTrue(set(e["law_any_of"]) <= known, e["id"])


class CaseFile(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir, ignore_errors=True)
        self.case = os.path.join(self.dir, "matter")
        bi.case_init(self.case, "Testoria")

    def edit(self, name, change):
        path = os.path.join(self.case, name + ".json")
        data = bi.load(path)
        change(data)
        bi.dump(path, data)

    def search(self, **kw):
        return dict({"id": "S-1", "layer": "IDENTITY", "source": "Register", "query": "testoria",
                     "territory": "IT", "run_at": "2026-12-17", "status": "COMPLETED", "hits": 0,
                     "limits": ""}, **kw)

    def evidence(self, **kw):
        return dict({"id": "E-1", "statement": "x", "statement_type": "ESTABLISHED_FACT",
                     "source": "Register", "url": "https://example.com", "document": "",
                     "acquired_at": "2026-12-17", "territory": "IT", "relevant_content": "x",
                     "reliability": "HIGH", "limits": "", "supports": []}, **kw)

    def score(self, name, value, evidence=("E-1",)):
        self.edit("risk-assessment",
                  lambda d: d["risks"][name].update(value=value, evidence_ids=list(evidence)))

    def errors(self):
        return " | ".join(bi.case_validate(self.case)[0])

    def test_new_case_is_valid_and_indeterminate(self):
        self.assertEqual(self.errors(), "")

    def test_init_never_overwrites(self):
        with self.assertRaises(SystemExit):
            bi.case_init(self.case, "Other")

    def test_blocked_search_cannot_report_zero_b43(self):
        self.edit("research-log", lambda d: d["searches"].append(
            self.search(status="BLOCKED", limits="CAPTCHA")))
        self.assertIn("cannot report hits", self.errors())

    def test_gap_needs_explanation(self):
        self.edit("research-log", lambda d: d["searches"].append(
            self.search(status="ERROR", hits=None)))
        self.assertIn("describe what this gap", self.errors())

    def test_score_without_evidence_rejected(self):
        self.score("ABSOLUTE_REFUSAL_RISK", 70, ())
        self.assertIn("a number needs evidence", self.errors())

    def test_unknown_evidence_rejected(self):
        self.score("ABSOLUTE_REFUSAL_RISK", 70, ("E-9",))
        self.assertIn("unknown evidence E-9", self.errors())

    def test_low_risk_on_thin_search_rejected(self):
        self.edit("evidence-index", lambda d: d["evidence"].append(self.evidence()))
        self.score("INFRINGEMENT_RISK", 15)
        self.assertIn("too thin", self.errors())

    def test_low_risk_on_real_search_accepted(self):
        self.edit("evidence-index", lambda d: d["evidence"].append(self.evidence()))
        self.edit("research-log", lambda d: d["searches"].append(self.search()))
        self.score("INFRINGEMENT_RISK", 15)
        self.score("SEARCH_COVERAGE", 65)
        self.assertEqual(self.errors(), "")

    def test_severe_conflict_must_be_blocking(self):
        self.edit("evidence-index", lambda d: d["evidence"].append(self.evidence()))
        self.score("INFRINGEMENT_RISK", 90)
        self.assertIn("blocking_conflicts", self.errors())

    def test_scores_out_of_range_or_called_probabilities(self):
        self.score("OPPOSITION_RISK", 140)
        self.edit("risk-assessment", lambda d: d.update(scores_are_probabilities=True))
        self.assertIn("out of range", self.errors())
        self.assertIn("scores_are_probabilities", self.errors())

    def test_fact_without_source_rejected(self):
        self.edit("evidence-index", lambda d: d["evidence"].append(self.evidence(url="")))
        self.assertIn("needs a URL or a document", self.errors())


class Opinion(unittest.TestCase):
    def check(self, text, on="2026-12-17"):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "o.md")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return " | ".join(bi.opinion_check(path, None, on)[0])

    def test_good_citation(self):
        self.assertEqual(self.check("Descriptive signs are refused [LAW:IT-CPI-13-1]."), "")

    def test_invented_records_b45(self):
        self.assertIn("not in the knowledge base", self.check("See [CASE:EU-BRANDIX]."))
        self.assertIn("C-999/19", self.check("As held in C-999/19, AI names are distinctive."))

    def test_known_case_number_passes(self):
        self.assertEqual(self.check("Judgment C-705/17 [CASE:EU-HANSSON]."), "")

    def test_weak_status_must_be_declared(self):
        self.assertIn("NOT_YET_EFFECTIVE", self.check("Two months [LAW:CN-TML-2026]."))
        self.assertEqual(self.check("Two months [LAW:CN-TML-2026] (not yet in force)."), "")

    def test_false_reassurance(self):
        self.assertIn("false reassurance", self.check("In short, the name is free."))
        self.assertIn("false reassurance", self.check("Il marchio è libero."))
        self.assertEqual(self.check("Nobody can say that the name is free: we never say the name is free."), "")

    def test_privilege_claim(self):
        self.assertIn("false reassurance", self.check("This memo is covered by attorney-client privilege."))


class Watch(unittest.TestCase):
    def snap(self, items, status="COMPLETED", date="2026-12-01"):
        return {"brand": "Testoria", "taken_at": date, "parameters": {},
                "sources": [{"source": "Register", "query": "testoria", "status": status}],
                "items": items}

    def item(self, key, **kw):
        return dict({"key": key, "kind": "TRADEMARK", "name": key, "source": "Register"}, **kw)

    def test_added_changed_gone(self):
        out = bi.watch_diff(self.snap([self.item("1", status="Filed"), self.item("2")]),
                            self.snap([self.item("1", status="Opposed"), self.item("3")]))
        self.assertEqual([i["key"] for i in out["added"]], ["3"])
        self.assertEqual([i["key"] for i in out["gone"]], ["2"])
        self.assertEqual(out["changed"][0]["changes"]["status"], ["Filed", "Opposed"])

    def test_failed_source_is_not_gone(self):
        out = bi.watch_diff(self.snap([self.item("1")]), self.snap([], status="BLOCKED"))
        self.assertEqual(out["gone"], [])
        self.assertEqual(len(out["cannot_tell"]), 1)

    def test_other_brand_refused(self):
        other = copy.deepcopy(self.snap([]))
        other["brand"] = "Altro"
        with self.assertRaises(SystemExit):
            bi.watch_diff(self.snap([]), other)


@unittest.skipUnless(shutil.which("git"), "git not installed")
class Privacy(unittest.TestCase):
    def setUp(self):
        self.repo = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.repo, ignore_errors=True)
        self.git("init", "-q")
        self.case = os.path.join(self.repo, "secret")
        os.makedirs(self.case)
        with open(os.path.join(self.case, "opinion.md"), "w") as handle:
            handle.write("x")

    def git(self, *args):
        subprocess.run(["git", "-C", self.repo, "-c", "user.name=t", "-c", "user.email=t@example.com",
                        *args], check=True, capture_output=True)

    def ignore(self):
        with open(os.path.join(self.repo, ".gitignore"), "w") as handle:
            handle.write("secret/\n")

    def test_unignored_folder_is_exposed(self):
        self.assertTrue(bi.privacy(self.case)["would_be_added"])

    def test_ignored_folder_is_not_exposed(self):
        self.ignore()
        self.assertFalse(bi.privacy(self.case)["exposed"])

    def test_ignore_does_not_hide_tracked_or_historical_files(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "x")
        self.ignore()
        self.assertTrue(bi.privacy(self.case)["tracked"])
        self.git("rm", "-rq", "--cached", "secret")
        self.git("commit", "-qm", "y")
        out = bi.privacy(self.case)
        self.assertEqual(out["tracked"], [])
        self.assertTrue(out["in_history"] and out["exposed"])


class Plugin(unittest.TestCase):
    """The prose refers to files, agents and commands that exist."""

    def test_references_exist(self):
        import re
        root = bi.ROOT
        agents = {f[:-3] for f in os.listdir(os.path.join(root, "agents"))}
        skills = set(os.listdir(os.path.join(root, "skills")))
        missing = []
        for base in ("agents", "skills", "references"):
            for folder, _, files in os.walk(os.path.join(root, base)):
                for name in files:
                    if not name.endswith(".md"):
                        continue
                    with open(os.path.join(folder, name), encoding="utf-8") as handle:
                        text = handle.read()
                    for m in re.findall(r"(?<!/)\bmarketing:([a-z-]+)", text):
                        if m not in agents | skills:
                            missing.append((name, "marketing:" + m))
                    for m in re.findall(r"/marketing:([a-z-]+)", text):
                        if m not in skills:
                            missing.append((name, "/marketing:" + m))
                    for m in re.findall(r"\[((?:LAW|CASE):[A-Z][A-Za-z0-9-]+)\]", text):
                        if m not in {r["id"] for r in bi.kb_records()}:
                            missing.append((name, m))
        self.assertEqual(missing, [])

    def test_old_command_form_documented(self):
        with open(os.path.join(bi.ROOT, "skills", "clearance", "SKILL.md"), encoding="utf-8") as f:
            self.assertIn("<name> [logo path] [countries] [sector]", f.read())

    def test_schemas_are_readable(self):
        for name in os.listdir(bi.SCHEMAS):
            with open(os.path.join(bi.SCHEMAS, name), encoding="utf-8") as handle:
                json.load(handle)


if __name__ == "__main__":
    unittest.main()
