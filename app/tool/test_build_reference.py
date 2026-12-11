"""Unit tests for build_reference.py.  Run:  python -m unittest discover -s app/tool -v

Parser tests use small inline values. Data-contract tests copy data/ into a temp folder and change
the copy only; data/ itself is never written.
"""
import csv
import datetime as dt
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_reference as br  # noqa: E402

DATA = br.DEFAULT_DATA
FIXED_TIME = dt.datetime(2026, 12, 11, 12, 0, tzinfo=dt.timezone(dt.timedelta(hours=7)))


def read_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write_rows(path, header, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        w.writerows(rows)


class TempData:
    """Copy of the CSV files in data/ (images are not copied)."""

    def __enter__(self):
        self.dir = tempfile.mkdtemp(prefix="refdata_")
        for name in os.listdir(DATA):
            if name.endswith(".csv"):
                shutil.copy(os.path.join(DATA, name), self.dir)
        return self.dir

    def __exit__(self, *exc):
        shutil.rmtree(self.dir, ignore_errors=True)


def build_ok(data_dir):
    ref, problems = br.build(data_dir, built_at=FIXED_TIME)
    return ref, problems


def strip_meta(ref):
    return {k: v for k, v in ref.items() if k != "ref_meta"}


class ParserTests(unittest.TestCase):
    def setUp(self):
        self.p = br.Problems()

    def test_opt_int_blank_is_none_not_zero(self):
        self.assertIsNone(br.opt_int("", "x", self.p))
        self.assertEqual(br.opt_int("0", "x", self.p, minimum=0), 0)
        self.assertEqual(self.p.errors, [])

    def test_opt_int_rejects_text_and_non_positive(self):
        br.opt_int("abc", "x", self.p)
        br.opt_int("0", "y", self.p, positive=True)
        self.assertEqual(len(self.p.errors), 2)

    def test_ai_options_semicolon_choice_plus_mixture(self):
        self.assertEqual(br.parse_ai_options("a;b+c"), [["a"], ["b", "c"]])
        self.assertEqual(br.parse_ai_options(" a ; b "), [["a"], ["b"]])
        self.assertEqual(br.parse_ai_options(""), [])

    def test_risk_months_simple_wrap_all_and_none(self):
        self.assertEqual(br.parse_risk_months("พ.ค.-มิ.ย.", "x", self.p), 0b110000)
        wrap = br.parse_risk_months("พ.ย.-มิ.ย.", "x", self.p)
        self.assertEqual([m for m in range(12) if wrap >> m & 1], [0, 1, 2, 3, 4, 5, 10, 11])
        self.assertEqual(br.parse_risk_months("ทุกเดือน (ม.ค.-ธ.ค.)", "x", self.p), 0xFFF)
        self.assertEqual(br.parse_risk_months("ไม่อยู่ในปฏิทินรายเดือน", "x", self.p), 0)
        self.assertEqual(self.p.errors, [])
        br.parse_risk_months("หน้าฝน", "x", self.p)
        self.assertEqual(len(self.p.errors), 1)

    def test_low_of_range(self):
        self.assertEqual(br.low_of_range("6-8", "x", self.p), 6)
        self.assertEqual(br.low_of_range("3", "x", self.p), 3)
        self.assertIsNone(br.low_of_range("", "x", self.p))

    def test_formulation_code(self):
        self.assertEqual(br.formulation_code("10% W/V SL"), "SL")
        self.assertEqual(br.formulation_code("25% WG"), "WG")
        self.assertIsNone(br.formulation_code("ไม่ระบุ"))

    def test_tank_mix_unknown_text_is_error(self):
        out = br.tank_mix_items("sulfur;สารใดก็ได้", {"sulfur"}, "x", self.p)
        self.assertEqual(out, ["sulfur", "GENERAL_ADVICE"])
        br.tank_mix_items("ข้อความใหม่", {"sulfur"}, "x", self.p)
        self.assertEqual(len(self.p.errors), 1)


class RealDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ref, cls.problems = build_ok(DATA)

    def test_builds_without_errors(self):
        self.assertEqual(self.problems.errors, [])

    def test_row_counts_match_csv(self):
        for table, fname in (("active_ingredient", "active_ingredients.csv"),
                             ("pest", "pests.csv"), ("recommendation", "recommendations.csv"),
                             ("rotation_sequence", "rotation_sequences.csv"),
                             ("spray_interval", "spray_intervals.csv"),
                             ("disease_rule", "disease_rules.csv"),
                             ("tank_mix_warning", "tank_mix_warnings.csv"),
                             ("source", "sources.csv"), ("pest_image", "pest_images.csv"),
                             ("product", "registered_products.csv")):
            with self.subTest(table=table):
                self.assertEqual(len(self.ref[table]), len(read_rows(os.path.join(DATA, fname))[1]))

    def test_blank_days_from_gen_start_is_null_not_zero(self):
        _, rows = read_rows(os.path.join(DATA, "pest_life_cycle.csv"))
        blanks = {(r["pest_id"], r["stage"]) for r in rows
                  if r["stage"] in br.STAGE_ORDER and r["days_from_gen_start"].strip() == ""}
        self.assertTrue(blanks)
        for s in self.ref["pest_stage_offset"]:
            if (s["pest_id"], s["stage"]) in blanks:
                self.assertIsNone(s["days_from_gen_start"])

    def test_once_per_generation_hexythiazox_and_propargite(self):
        once = {a["id"] for a in self.ref["active_ingredient"] if a["once_per_generation"]}
        self.assertEqual(once, {"hexythiazox", "propargite"})

    def test_bee_toxicity_values_and_counts_follow_file(self):
        _, rows = read_rows(os.path.join(DATA, "active_ingredients.csv"))
        for level in ("high", "moderate", "low"):
            with self.subTest(level=level):
                self.assertEqual(
                    sum(a["bee_toxicity"] == level for a in self.ref["active_ingredient"]),
                    sum(r["bee_toxicity"] == level for r in rows))
        self.assertTrue({a["bee_toxicity"] for a in self.ref["active_ingredient"]}
                        <= {None, "high", "moderate", "low"})

    def test_every_insect_and_mite_has_window(self):
        have = {w["pest_id"] for w in self.ref["pest_window"]}
        for p in self.ref["pest"]:
            if p["type"] in br.PEST_TYPES_ARTHROPOD:
                self.assertIn(p["id"], have)

    def test_powdery_mildew_has_two_rows_keyed_by_substance(self):
        rows = [r for r in self.ref["spray_interval"] if r["target_id"] == "powdery_mildew"]
        by_ai = {tuple(r["applies_to_active_ingredient_ids"]): r["interval_days_min"] for r in rows}
        self.assertEqual(set(by_ai), {("sulfur",), ("benomyl",)})

    def test_hint_only_on_user_setting_and_v2_column_not_exported(self):
        for r in self.ref["spray_interval"]:
            if r["hint_interval_text_th"]:
                self.assertEqual(r["interval_basis"], "user_setting")
                self.assertIsNone(r["interval_days_min"])
            self.assertNotIn("v2_interval_days_by_moa_group", r)

    def test_rotation_options_are_lists_of_lists(self):
        for r in self.ref["rotation_sequence"]:
            self.assertTrue(r["ai_options"])
            self.assertTrue(all(isinstance(o, list) and o for o in r["ai_options"]))


class DataContractTests(unittest.TestCase):
    def test_columns_read_by_name_not_position(self):
        base, _ = build_ok(DATA)
        with TempData() as d:
            for name in os.listdir(d):
                header, rows = read_rows(os.path.join(d, name))
                write_rows(os.path.join(d, name), list(reversed(header)), rows)
            moved, _ = build_ok(d)
        self.assertEqual(strip_meta(moved), strip_meta(base))

    def test_missing_column_stops_build(self):
        with TempData() as d:
            path = os.path.join(d, "spray_intervals.csv")
            header, rows = read_rows(path)
            header.remove("interval_basis")
            write_rows(path, header, [{k: r[k] for k in header} for r in rows])
            with self.assertRaises(br.BuildFailed) as cm:
                br.build(d)
        self.assertIn("interval_basis", str(cm.exception))

    def _intervals_with(self, mutate):
        with TempData() as d:
            path = os.path.join(d, "spray_intervals.csv")
            header, rows = read_rows(path)
            mutate(rows)
            write_rows(path, header, rows)
            return br.build(d)

    def test_same_substance_twice_for_one_target_stops_build(self):
        def dup(rows):
            pm = next(r for r in rows if r["target_id"] == "powdery_mildew"
                      and r["applies_to_active_ingredient_ids"] == "benomyl")
            pm["applies_to_active_ingredient_ids"] = "sulfur"
        with self.assertRaises(br.BuildFailed):
            self._intervals_with(dup)

    def test_hint_on_source_row_stops_build(self):
        def bad(rows):
            next(r for r in rows if r["interval_basis"] == "source")["hint_interval_text_th"] = "x"
        with self.assertRaises(br.BuildFailed):
            self._intervals_with(bad)

    def test_bad_bee_value_stops_build(self):
        with TempData() as d:
            path = os.path.join(d, "active_ingredients.csv")
            header, rows = read_rows(path)
            rows[0]["bee_toxicity"] = "สูง"
            write_rows(path, header, rows)
            with self.assertRaises(br.BuildFailed):
                br.build(d)

    def test_data_folder_is_not_modified(self):
        before = {n: os.path.getmtime(os.path.join(DATA, n)) for n in os.listdir(DATA)
                  if n.endswith(".csv")}
        with tempfile.TemporaryDirectory() as out:
            self.assertEqual(br.main(["--out", os.path.join(out, "r.json")]), 0)
        after = {n: os.path.getmtime(os.path.join(DATA, n)) for n in before}
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
