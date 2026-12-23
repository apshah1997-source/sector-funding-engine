"""Run from the main folder: python3 -m unittest discover tests"""
import sys, tempfile, unittest
from pathlib import Path
import contextlib, io, shutil
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import engine as e

def row(**k):
    r = dict(event_id="x", company="Co", country="India", event_type="round", stage="seed", date="2026-01-05",
             amount="1000000", currency="USD", amount_covers="equity", who_paid="", use_case="timing", level="system",
             maturity="product", what_happened="", source_url="https://a.com/1", note="")
    r.update(k)
    return r

class Rejects(unittest.TestCase):
    def test_rows_without_a_usable_source(self):
        for bad in ("", "n/a", "a.com", "https://www.linkedin.com/in/x", "https://in.linkedin.com/x"):
            events, _, rejected, _ = e.clean_events([row(source_url=bad)])
            self.assertEqual((len(events), len(rejected)), (0, 1), bad)
    def test_bad_labels_and_amounts(self):
        for bad in (dict(maturity="ready"), dict(level="box"), dict(amount="lots"), dict(currency=""), dict(use_case="magic")):
            self.assertEqual(len(e.clean_events([row(**bad)], {"timing"})[2]), 1, bad)

class Merging(unittest.TestCase):
    def test_exact_repeat_dropped(self):
        events, _, _, repeats = e.clean_events([row(), row()])
        self.assertEqual((len(events), repeats), (1, 1))
    def test_two_sources_agree(self):
        events, conflicts, _, _ = e.clean_events([row(), row(source_url="https://b.com/1", date="2026-01-09")])
        self.assertEqual((len(events), events[0]["source_count"], conflicts), (1, 2, []))
    def test_conflict_keeps_every_value(self):
        events, conflicts, _, _ = e.clean_events([row(), row(source_url="https://b.com/1", amount="2000000")])
        self.assertEqual(events[0]["amount"], "USD 1M | USD 2M")
        self.assertEqual(len(conflicts), 1)
    def test_same_number_other_currency_is_a_conflict(self):
        self.assertEqual(len(e.clean_events([row(), row(source_url="https://b.com/1", currency="AUD")])[1]), 1)
    def test_blank_or_unclear_is_not_a_conflict(self):
        self.assertEqual(e.clean_events([row(), row(source_url="https://b.com/1", amount="", maturity="unclear")])[1], [])
    def test_possible_duplicate_warning(self):
        events = e.clean_events([row(), row(event_id="y", source_url="https://b.com/1")])[0]
        self.assertEqual(e.possible_duplicates(events), [("x", "y")])

class StageMap(unittest.TestCase):
    def test_conflicted_and_mixed_money_is_not_added(self):
        raw = [row(), row(event_id="y", company="B", amount="5000000", amount_covers="mixed"),
               row(event_id="z", company="C"), row(event_id="z", company="C", amount="9000000", source_url="https://b.com/1")]
        seed = [l for l in e.stage_map(e.clean_events(raw)[0]).splitlines() if l.startswith("| seed")][0]
        self.assertIn("| USD 1M |", seed)
        self.assertIn("mixed", seed)
        self.assertIn("conflict", seed)

class Years(unittest.TestCase):
    def test_years(self):
        self.assertEqual(e.years("2018-07", "2026-02"), "7.6")
        self.assertEqual(e.years("2007", "2026-02"), "about 19")
        self.assertEqual(e.years("", "2026-02"), "can't tell")

class Verdicts(unittest.TestCase):
    def test_saved_and_latest_wins(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "v.csv"
            e.add_verdict("s", "Co", "watch", "early", p)
            e.add_verdict("s", "Co", "chase", "order seen", p)
            self.assertEqual(e.current_verdicts("s", p)["Co"]["verdict"], "chase")
            self.assertEqual(len(e.read_csv(p)), 2)
    def test_reason_required(self):
        with self.assertRaises(SystemExit):
            e.add_verdict("s", "Co", "watch", " ", Path("unused.csv"))

class Gate(unittest.TestCase):
    def test_unapproved_sectors_will_not_run(self):
        for s in ("defence_subsystems", "semiconductors"):
            with self.assertRaises(SystemExit):
                e.run(s)

class WholeRun(unittest.TestCase):
    """Runs the real data. This catches mismatches between files that small tests miss."""
    def test_quantum_sensing_joins_up(self):
        e.run("quantum_sensing")
        out = e.ROOT / "out" / "quantum_sensing"
        self.assertNotIn("MISSING", (out / "2_matcher.md").read_text(encoding="utf-8"))
        self.assertNotIn("NOT YET CHALLENGED", (out / "3_challenger.md").read_text(encoding="utf-8"))
        self.assertEqual(e.read_csv(out / "rejected.csv"), [])
    def test_old_rounds_left_out_of_map(self):
        text = e.stage_map(e.clean_events([row(date="2018-07")])[0], "2025-01")
        self.assertIn("left out: Co seed", text)

class OpenedPages(unittest.TestCase):
    def test_unlisted_or_unopened_pages_count_as_unopened(self):
        known = {"https://a.com/1": "full page", "https://b.com/1": "not opened"}
        self.assertFalse(e.unopened("https://a.com/1", known))
        self.assertTrue(e.unopened("https://b.com/1", known))
        self.assertTrue(e.unopened("https://c.com/1", known))
    def test_mark_resting_on_an_unopened_page_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            copy = Path(d) / "repo"
            shutil.copytree(e.ROOT, copy)
            path = copy / "data" / "quantum_sensing" / "sources.csv"
            rows = e.read_csv(path)
            target = e.read_csv(copy / "data" / "quantum_sensing" / "matches.csv")[0]["source_url"]
            for r in rows:
                if r["source_url"] == target:
                    r["read"] = "not opened"
            e.write_csv(path, rows, list(rows[0]))
            old, e.ROOT = e.ROOT, copy
            try:
                with contextlib.redirect_stdout(io.StringIO()) as printed:
                    e.run("quantum_sensing")
            finally:
                e.ROOT = old
            self.assertIn("rests on a page that was not opened", printed.getvalue())

class Without(unittest.TestCase):
    def test_named_company_is_taken_out(self):
        events = e.clean_events([row(), row(event_id="y", company="Big", amount="9000000")])[0]
        full, without = e.stage_maps(events, "", "Big").split("## Without Big")
        self.assertIn("USD 10M", full)
        self.assertIn("USD 1M", without)

class Private(unittest.TestCase):
    def test_private_folder_must_be_outside(self):
        with self.assertRaises(SystemExit):
            e.run("quantum_sensing", e.ROOT / "data")

class Challenger(unittest.TestCase):
    def test_unchallenged_conclusion_is_reported(self):
        self.assertEqual(e.challenge_table([], {"C1": "claim"})[1], ["C1: claim"])

if __name__ == "__main__":
    unittest.main()
