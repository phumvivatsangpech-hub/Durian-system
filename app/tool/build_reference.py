"""Build assets/reference.json from data/*.csv (docs/v1-prototype-design.md section 1.2).

Usage (from the project root):
    python app/tool/build_reference.py            # reads data/, writes app/assets/reference.json
    python app/tool/build_reference.py --check    # validate only, write nothing

Rules
- Every CSV is read by column NAME (csv.DictReader), never by position. A missing column stops the build.
- Files in data/ are never modified. All academic values come from the files; this script only
  reshapes and validates them. If a check fails the script prints every problem and exits with code 1
  without writing the output file.
- weather_rule (phase 4) is not built yet.
"""
from __future__ import annotations

import argparse
import csv
import datetime as _dt
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DEFAULT_DATA = os.path.join(PROJECT_ROOT, "data")
DEFAULT_OUT = os.path.join(PROJECT_ROOT, "app", "assets", "reference.json")

SCHEMA_VERSION = 1

# Allowed values (data contract). bee_toxicity widened to high/moderate/low by owner decision Q43
# (see data/_build/build_data.py comments); the app still only warns on "high" until told otherwise.
BEE_TOXICITY_VALUES = {"", "high", "moderate", "low"}
STAGE_ORDER = ["egg", "nymph_or_larva", "pupa", "adult"]
TARGET_TYPES = {"pest_group", "disease"}
ROLES = {"rotation", "supplementary"}
INTERVAL_BASES = {"source", "user_setting"}
PEST_TYPE_DISEASE = "โรค"
PEST_TYPES_ARTHROPOD = {"แมลง", "ไร"}

THAI_MONTHS = ["ม.ค.", "ก.พ.", "มี.ค.", "เม.ย.", "พ.ค.", "มิ.ย.",
               "ก.ค.", "ส.ค.", "ก.ย.", "ต.ค.", "พ.ย.", "ธ.ค."]
RISK_MONTHS_NONE = "ไม่อยู่ในปฏิทินรายเดือน"

# Text categories in tank_mix_warnings.csv -> codes (design 1.2). Unknown text stops the build.
TANK_MIX_CODES = {
    "สารกำจัดแมลง สารกำจัดไร หรือยากันราทุกชนิด": "ANY_PESTICIDE",
    "ฮอร์โมนพืชหรือสารควบคุมการเจริญเติบโต": "HORMONE",
    "สารปฏิชีวนะ (ยาฆ่าเชื้อแบคทีเรีย)": "ANTIBIOTIC",
    "ยากันราที่อยู่กลุ่มเดียวกัน": "SAME_FUNGICIDE_GROUP",
    "ยากันราอีกตัวในกลุ่มเดียวกัน": "SAME_FUNGICIDE_GROUP",
    "สารใดก็ได้": "GENERAL_ADVICE",
    "สารอื่นที่ฉลากหรือคำแนะนำไม่ได้บอกว่าผสมกันได้": "GENERAL_ADVICE",
    "น้ำที่เป็นกรดจัดหรือด่างจัด (นอกช่วง pH 6.5-7)": "CONDITION_EXTREME_PH",
    "น้ำหรือปุ๋ยที่ละลายแล้วมีฤทธิ์เป็นด่างจัด": "CONDITION_ALKALINE",
    "น้ำที่เป็นกรด หรือสารเสริมประสิทธิภาพที่ทำให้น้ำเป็นกรด": "CONDITION_ACIDIC",
    "อากาศร้อนจัดหรืออากาศแห้งมาก": "CONDITION_HOT_DRY",
}


class Problems:
    """Collects every validation problem so the owner sees all of them in one run."""

    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: str, msg: str) -> None:
        self.errors.append(f"{where}: {msg}")

    def warn(self, where: str, msg: str) -> None:
        self.warnings.append(f"{where}: {msg}")


class BuildFailed(Exception):
    def __init__(self, problems: Problems):
        super().__init__("\n".join(problems.errors))
        self.problems = problems


# ---------------------------------------------------------------- reading

def read_csv(path: str, required: list[str], problems: Problems) -> list[dict]:
    """Read a CSV by header name. Returns rows with a 'line' key (file line number) added."""
    name = os.path.basename(path)
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames or []
        missing = [c for c in required if c not in header]
        if missing:
            problems.error(name, "ไม่มีคอลัมน์ " + ", ".join(missing))
            return []
        if len(set(header)) != len(header):
            problems.error(name, "มีชื่อคอลัมน์ซ้ำ")
        rows = []
        for i, row in enumerate(reader, start=2):
            if None in row:  # more cells than header
                problems.error(f"{name}:{i}", "จำนวนช่องมากกว่าหัวตาราง")
            clean = {k: (v or "").strip() for k, v in row.items() if k is not None}
            clean["line"] = i
            rows.append(clean)
        return rows


# ---------------------------------------------------------------- value parsers

def opt_int(value: str, where: str, problems: Problems, *, positive: bool = False,
            minimum: int | None = None) -> int | None:
    """Blank -> None (never 0). Anything else must be a whole number."""
    if value == "":
        return None
    if not re.fullmatch(r"-?\d+", value):
        problems.error(where, f"ต้องเป็นจำนวนเต็มหรือว่าง ได้ '{value}'")
        return None
    n = int(value)
    if positive and n <= 0:
        problems.error(where, f"ต้องเป็นจำนวนเต็มบวก ได้ {n}")
    if minimum is not None and n < minimum:
        problems.error(where, f"ต้องไม่น้อยกว่า {minimum} ได้ {n}")
    return n


def opt_number(value: str, where: str, problems: Problems) -> float | int | None:
    if value == "":
        return None
    try:
        f = float(value)
    except ValueError:
        problems.error(where, f"ต้องเป็นตัวเลขหรือว่าง ได้ '{value}'")
        return None
    return int(f) if f.is_integer() else f


def flag01(value: str, where: str, problems: Problems, *, allow_blank: bool = True) -> bool:
    if value == "" and allow_blank:
        return False
    if value not in ("0", "1"):
        problems.error(where, f"ต้องเป็น 0 หรือ 1{' หรือว่าง' if allow_blank else ''} ได้ '{value}'")
        return False
    return value == "1"


def split_list(value: str, sep: str = ";") -> list[str]:
    return [p.strip() for p in value.split(sep) if p.strip()]


def parse_ai_options(value: str) -> list[list[str]]:
    """'a;b+c' -> [['a'], ['b', 'c']]  (';' = choose one, '+' = mixture, all parts required)."""
    return [[p.strip() for p in opt.split("+") if p.strip()] for opt in split_list(value, ";")]


def parse_risk_months(text: str, where: str, problems: Problems) -> int:
    """Thai month range text -> 12-bit mask (bit 0 = January). Ranges may wrap (พ.ย.-มิ.ย.)."""
    if text == "" or text == RISK_MONTHS_NONE:
        return 0
    m = re.search(r"\(([^)]*)\)", text)
    body = m.group(1) if m else text
    mask = 0
    for part in split_list(body, ","):
        ends = [e.strip() for e in part.split("-")]
        if len(ends) == 1:
            ends = ends * 2
        if len(ends) != 2 or any(e not in THAI_MONTHS for e in ends):
            problems.error(where, f"อ่านช่วงเดือนไม่ได้ '{text}'")
            return 0
        a, b = THAI_MONTHS.index(ends[0]), THAI_MONTHS.index(ends[1])
        i = a
        while True:
            mask |= 1 << i
            if i == b:
                break
            i = (i + 1) % 12
    return mask


def low_of_range(value: str, where: str, problems: Problems) -> int | None:
    """'6-8' -> 6, '3' -> 3, '' -> None (design 1.2: ranges use the low value)."""
    if value == "":
        return None
    m = re.fullmatch(r"(\d+)\s*(?:-\s*(\d+))?", value)
    if not m:
        problems.error(where, f"อ่านจำนวนครั้งต่อปีไม่ได้ '{value}'")
        return None
    return int(m.group(1))


def formulation_code(concentration: str) -> str | None:
    """'10% W/V SL' -> 'SL'. Display/mixing-order helper only; None when not recognisable."""
    tokens = concentration.split()
    if tokens and re.fullmatch(r"[A-Z]{1,3}", tokens[-1]):
        return tokens[-1]
    return None


def tank_mix_items(value: str, ai_ids: set[str], where: str, problems: Problems) -> list[str]:
    out = []
    for part in split_list(value, ";"):
        if part in ai_ids:
            out.append(part)
        elif part in TANK_MIX_CODES:
            out.append(TANK_MIX_CODES[part])
        else:
            problems.error(where, f"ไม่รู้จักรายการ '{part}' (ไม่ใช่ id สาร และไม่อยู่ในตารางรหัสประเภท)")
    return out


# ---------------------------------------------------------------- build

def csv_fingerprint(data_dir: str) -> str:
    h = hashlib.sha256()
    for name in sorted(os.listdir(data_dir)):
        if name.endswith(".csv"):
            h.update(name.encode())
            with open(os.path.join(data_dir, name), "rb") as f:
                h.update(f.read())
    return h.hexdigest()[:12]


def build(data_dir: str, built_at: _dt.datetime | None = None) -> tuple[dict, Problems]:
    """Return (reference dict, problems). Raises BuildFailed if any error was found."""
    p = Problems()
    path = lambda n: os.path.join(data_dir, n)  # noqa: E731

    sources = read_csv(path("sources.csv"), ["id", "author_or_org", "year", "title", "publisher",
                                               "doi_or_url", "accessed_date"], p)
    moa = read_csv(path("moa_groups.csv"), ["moa_system", "group_code", "subgroup",
                                            "group_name_and_moa", "resistance_risk"], p)
    ais = read_csv(path("active_ingredients.csv"), [
        "id", "name_th", "name_en", "type", "moa_system", "moa_group_code", "moa_subgroup",
        "chemical_group", "thai_status", "precautions", "once_per_generation", "rainfast_hours",
        "bee_toxicity", "bee_verified", "verification_status", "source_ids", "max_per_year"], p)
    pests = read_csv(path("pests.csv"), ["id", "type", "name_th", "name_th_alt", "visual_group",
                                         "non_chemical_control", "notes"], p)
    life = read_csv(path("pest_life_cycle.csv"), ["pest_id", "stage", "rotation_window_days",
                                                  "is_app_value", "is_estimate",
                                                  "days_from_gen_start", "stage_desc_th"], p)
    recs = read_csv(path("recommendations.csv"), [
        "pest_id", "active_ingredient_id", "formulation", "rate", "timing_or_threshold", "phi_days",
        "recommendation_type", "verification_status", "source_ids"], p)
    drules = read_csv(path("disease_rules.csv"), [
        "disease_id", "frac_group", "active_ingredient_ids", "risk_months_east",
        "max_consecutive_same_group", "max_per_year", "app_message_th", "crop_basis"], p)
    tmix = read_csv(path("tank_mix_warnings.csv"), ["item_a", "item_b", "problem_type",
                                                    "farmer_message", "source_ids",
                                                    "verification_status"], p)
    prods = read_csv(path("registered_products.csv"), [
        "active_ingredient_id", "trade_name", "registration_number", "registrant",
        "concentration_formulation", "registration_expiry", "label_phi_days_durian",
        "verification_status"], p)
    ident = read_csv(path("pest_identification.csv"), ["pest_id"], p)
    images = read_csv(path("pest_images.csv"), ["pest_id", "file_path", "shows",
                                                "photographer_or_owner", "license_status"], p)
    rot = read_csv(path("rotation_sequences.csv"), [
        "target_type", "target_id", "step", "role", "moa_group_code", "active_ingredient_ids",
        "basis_pest_ids", "inferred_for_group", "reason_th", "source_ids", "verification_status"], p)
    intervals = read_csv(path("spray_intervals.csv"), [
        "target_type", "target_id", "basis_pest_ids", "inferred_for_group", "interval_days_min",
        "interval_days_max", "interval_days_lifecycle", "interval_basis",
        "applies_to_active_ingredient_ids", "sprays_per_outbreak_typical", "timing_note_th",
        "source_ids", "verification_status", "hint_interval_text_th", "hint_source_ids"], p)
    # v2_interval_days_by_moa_group is deliberately NOT read in v1 (coordinator note 11 Dec 2569).
    uncle_path = path("uncle_products.csv")
    uncle = read_csv(uncle_path, ["active_ingredient_id", "trade_name", "registration_number"], p) \
        if os.path.exists(uncle_path) else []
    if p.errors:  # missing columns: nothing below is meaningful
        raise BuildFailed(p)

    source_ids = {r["id"] for r in sources}
    ai_ids = {r["id"] for r in ais}
    pest_by_id = {r["id"]: r for r in pests}
    moa_main = {(r["moa_system"], r["group_code"]) for r in moa if r["subgroup"] == ""}
    moa_codes = {r["group_code"] for r in moa}

    def check_sources(where: str, value: str) -> list[str]:
        ids = split_list(value)
        for s in ids:
            if s not in source_ids:
                p.warn(where, f"source_id '{s}' ไม่มีใน sources.csv")
        return ids

    def check_ais(where: str, ids: list[str]) -> None:
        for a in ids:
            if a not in ai_ids:
                p.error(where, f"id สาร '{a}' ไม่มีใน active_ingredients.csv")

    # active_ingredient
    out_ai = []
    for r in ais:
        w = f"active_ingredients.csv:{r['line']} ({r['id']})"
        if r["once_per_generation"] not in ("", "1"):
            p.error(w, f"once_per_generation ต้องเป็น 1 หรือว่าง ได้ '{r['once_per_generation']}'")
        if r["bee_toxicity"] not in BEE_TOXICITY_VALUES:
            p.error(w, f"bee_toxicity ต้องเป็น {sorted(BEE_TOXICITY_VALUES - {''})} หรือว่าง "
                       f"ได้ '{r['bee_toxicity']}'")
        if r["moa_group_code"] and (r["moa_system"], r["moa_group_code"]) not in moa_main:
            p.error(w, f"กลุ่ม {r['moa_system']} {r['moa_group_code']} ไม่มีใน moa_groups.csv")
        out_ai.append({
            "id": r["id"], "name_th": r["name_th"], "name_en": r["name_en"], "type": r["type"],
            "moa_system": r["moa_system"] or None, "moa_group_code": r["moa_group_code"] or None,
            "moa_subgroup": r["moa_subgroup"] or None, "chemical_group": r["chemical_group"],
            "thai_status": r["thai_status"], "precautions": r["precautions"],
            "once_per_generation": r["once_per_generation"] == "1",
            "rainfast_hours": opt_number(r["rainfast_hours"], w + " rainfast_hours", p),
            "bee_toxicity": r["bee_toxicity"] or None,
            "bee_verified": flag01(r["bee_verified"], w + " bee_verified", p, allow_blank=False),
            "max_per_year": opt_int(r["max_per_year"], w + " max_per_year", p, positive=True),
            "verification_status": r["verification_status"],
            "source_ids": check_sources(w, r["source_ids"]),
        })

    out_moa = [{"moa_system": r["moa_system"], "group_code": r["group_code"],
                "group_name_and_moa": r["group_name_and_moa"],
                "resistance_risk": r["resistance_risk"] or None}
               for r in moa if r["subgroup"] == ""]

    # product (registered + uncle)
    out_prod = []
    seen_reg = set()
    for src_rows, list_source, fname in ((prods, "registered", "registered_products.csv"),
                                         (uncle, "uncle", "uncle_products.csv")):
        for r in src_rows:
            w = f"{fname}:{r['line']}"
            reg = r["registration_number"]
            if reg and reg in seen_reg:
                p.error(w, f"เลขทะเบียนซ้ำ '{reg}'")
            seen_reg.add(reg)
            ai_list = split_list(r["active_ingredient_id"], "+")
            check_ais(w, ai_list)
            expiry = r.get("registration_expiry", "")
            if expiry and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", expiry):
                p.error(w, f"registration_expiry ต้องเป็น YYYY-MM-DD ได้ '{expiry}'")
            conc = r.get("concentration_formulation", "")
            out_prod.append({
                "id": reg or f"{list_source}:{r['line']}", "trade_name": r["trade_name"],
                "ai_ids": ai_list, "concentration_formulation": conc,
                "formulation_code": formulation_code(conc), "registration_number": reg or None,
                "registration_expiry": expiry or None, "registrant": r.get("registrant", ""),
                "label_phi_days_durian": opt_int(r.get("label_phi_days_durian", ""),
                                                 w + " label_phi_days_durian", p, minimum=0),
                "list_source": list_source,
                "verification_status": r.get("verification_status", ""),
            })

    # pest + non-chemical
    out_pest, out_nonchem = [], []
    for r in pests:
        out_pest.append({"id": r["id"], "type": r["type"], "name_th": r["name_th"],
                         "name_th_alt": r["name_th_alt"], "visual_group": r["visual_group"] or None,
                         "notes": r["notes"]})
        if r["non_chemical_control"]:
            out_nonchem.append({"pest_id": r["id"], "visual_group": r["visual_group"] or None,
                                "text": r["non_chemical_control"]})

    # pest_window + pest_stage_offset
    windows: dict[str, dict] = {}
    gen_pests = set()
    for r in life:
        w = f"pest_life_cycle.csv:{r['line']} ({r['pest_id']} {r['stage']})"
        if r["pest_id"] not in pest_by_id:
            p.error(w, "pest_id ไม่มีใน pests.csv")
        if r["stage"] == "generation":
            gen_pests.add(r["pest_id"])
        if flag01(r["is_app_value"], w + " is_app_value", p):
            if r["pest_id"] in windows:
                p.error(w, "มีแถว is_app_value = 1 มากกว่า 1 แถว")
            win = opt_int(r["rotation_window_days"], w + " rotation_window_days", p, positive=True)
            if win is None:
                p.error(w, "แถว is_app_value = 1 ต้องมี rotation_window_days")
            windows[r["pest_id"]] = {"pest_id": r["pest_id"], "window_days": win,
                                     "is_estimate": flag01(r["is_estimate"], w + " is_estimate", p)}
    for pid in sorted(gen_pests - set(windows)):
        p.error("pest_life_cycle.csv", f"{pid} มีแถว generation แต่ไม่มีแถว is_app_value = 1")
    for r in pests:
        if r["type"] in PEST_TYPES_ARTHROPOD and r["id"] not in windows:
            p.error("pest_life_cycle.csv", f"{r['id']} ({r['type']}) ไม่มีแถว is_app_value = 1 "
                                            "(ต้องมีค่าจริงหรือค่าประมาณ is_estimate = 1)")
    out_stage = []
    for r in life:
        if r["stage"] not in STAGE_ORDER:
            continue
        w = f"pest_life_cycle.csv:{r['line']} ({r['pest_id']} {r['stage']})"
        d = opt_int(r["days_from_gen_start"], w + " days_from_gen_start", p, minimum=0)
        win = windows.get(r["pest_id"], {}).get("window_days")
        if d is not None and win is not None and d >= win:
            p.error(w, f"days_from_gen_start ({d}) ต้องน้อยกว่า rotation_window_days ({win})")
        out_stage.append({"pest_id": r["pest_id"], "stage": r["stage"],
                          "days_from_gen_start": d, "stage_desc_th": r["stage_desc_th"] or None})
    out_stage.sort(key=lambda s: (s["pest_id"], STAGE_ORDER.index(s["stage"])))

    # visual_group: shortest window among species in the group that have one
    out_vg = []
    groups: dict[str, list[dict]] = {}
    for r in pests:
        if r["visual_group"]:
            groups.setdefault(r["visual_group"], []).append(r)
    for name, members in groups.items():
        types = {m["type"] for m in members}
        if len(types) > 1:
            p.warn("pests.csv", f"visual_group '{name}' มีหลายประเภท {sorted(types)}")
        best = None
        for m in members:  # pests.csv order breaks ties
            win = windows.get(m["id"])
            if win and win["window_days"] is not None and (
                    best is None or win["window_days"] < best["window_days"]):
                best = win
        out_vg.append({"name": name, "type": members[0]["type"],
                       "window_days": best["window_days"] if best else None,
                       "window_pest_id": best["pest_id"] if best else None,
                       "is_estimate": best["is_estimate"] if best else None,
                       "pest_ids": [m["id"] for m in members]})

    # recommendation
    out_rec = []
    for r in recs:
        w = f"recommendations.csv:{r['line']}"
        if r["pest_id"] not in pest_by_id:
            p.error(w, f"pest_id '{r['pest_id']}' ไม่มีใน pests.csv")
        ai_list = split_list(r["active_ingredient_id"], "+")
        check_ais(w, ai_list)
        out_rec.append({"pest_id": r["pest_id"], "ai_ids": ai_list, "formulation": r["formulation"],
                        "rate": r["rate"], "timing_or_threshold": r["timing_or_threshold"],
                        "phi_days": opt_int(r["phi_days"], w + " phi_days", p, minimum=0),
                        "recommendation_type": r["recommendation_type"],
                        "verification_status": r["verification_status"],
                        "source_ids": check_sources(w, r["source_ids"])})

    # disease_rule
    out_dr = []
    for r in drules:
        w = f"disease_rules.csv:{r['line']} ({r['disease_id']})"
        if pest_by_id.get(r["disease_id"], {}).get("type") != PEST_TYPE_DISEASE:
            p.error(w, "disease_id ไม่ใช่โรคใน pests.csv")
        if r["frac_group"] and r["frac_group"] not in moa_codes:
            p.error(w, f"frac_group '{r['frac_group']}' ไม่มีใน moa_groups.csv")
        ai_list = split_list(r["active_ingredient_ids"])
        check_ais(w, ai_list)
        out_dr.append({
            "disease_id": r["disease_id"], "frac_group": r["frac_group"] or None, "ai_ids": ai_list,
            "risk_months": parse_risk_months(r["risk_months_east"], w, p),
            "risk_months_text": r["risk_months_east"],
            "max_consecutive": opt_int(r["max_consecutive_same_group"], w + " max_consecutive", p,
                                       positive=True),
            "max_per_year_low": low_of_range(r["max_per_year"], w + " max_per_year", p),
            "max_per_year_text": r["max_per_year"], "app_message_th": r["app_message_th"],
            "crop_basis": r["crop_basis"]})

    # tank_mix_warning
    out_tm = []
    for r in tmix:
        w = f"tank_mix_warnings.csv:{r['line']}"
        out_tm.append({"item_a": tank_mix_items(r["item_a"], ai_ids, w + " item_a", p),
                       "item_b": tank_mix_items(r["item_b"], ai_ids, w + " item_b", p),
                       "problem_type": r["problem_type"], "farmer_message": r["farmer_message"],
                       "source_ids": check_sources(w, r["source_ids"]),
                       "verification_status": r["verification_status"]})

    # pest_identification (all columns) / pest_image / source
    out_ident = [{k: v for k, v in r.items() if k != "line"} for r in ident]
    out_img = []
    for r in images:
        w = f"pest_images.csv:{r['line']}"
        if r["pest_id"] not in pest_by_id:
            p.error(w, f"pest_id '{r['pest_id']}' ไม่มีใน pests.csv")
        if not os.path.exists(os.path.join(data_dir, r["file_path"])):
            p.warn(w, f"ไม่พบไฟล์รูป {r['file_path']}")
        out_img.append({"pest_id": r["pest_id"], "asset_path": "assets/" + r["file_path"],
                        "shows": r["shows"], "photographer_or_owner": r["photographer_or_owner"],
                        "license_status": r["license_status"]})
    out_src = [{k: v for k, v in r.items() if k != "line"} for r in sources]

    # rotation_sequence + spray_interval share target checks
    visual_groups = set(groups)

    def check_target(w: str, ttype: str, tid: str) -> None:
        if ttype not in TARGET_TYPES:
            p.error(w, f"target_type ต้องเป็น {sorted(TARGET_TYPES)} ได้ '{ttype}'")
        elif ttype == "pest_group" and tid not in visual_groups:
            p.error(w, f"target_id '{tid}' ไม่มีใน visual_group ของ pests.csv")
        elif ttype == "disease" and pest_by_id.get(tid, {}).get("type") != PEST_TYPE_DISEASE:
            p.error(w, f"target_id '{tid}' ไม่ใช่โรคใน pests.csv")

    def check_basis(w: str, value: str) -> list[str]:
        ids = split_list(value)
        for b in ids:
            if b not in pest_by_id:
                p.error(w, f"basis_pest_ids '{b}' ไม่มีใน pests.csv")
        return ids

    out_rot = []
    steps: dict[tuple[str, str], list[int]] = {}
    for r in rot:
        w = f"rotation_sequences.csv:{r['line']} ({r['target_id']})"
        check_target(w, r["target_type"], r["target_id"])
        if r["role"] not in ROLES:
            p.error(w, f"role ต้องเป็น {sorted(ROLES)} ได้ '{r['role']}'")
        step = opt_int(r["step"], w + " step", p, positive=True)
        if r["role"] == "rotation":
            if step is None:
                p.error(w, "role = rotation ต้องมี step")
            else:
                steps.setdefault((r["target_type"], r["target_id"]), []).append(step)
        elif r["role"] == "supplementary" and r["step"] != "":
            p.error(w, "role = supplementary ต้องเว้น step ว่าง")
        if r["moa_group_code"] not in moa_codes:
            p.error(w, f"moa_group_code '{r['moa_group_code']}' ไม่มีใน moa_groups.csv")
        options = parse_ai_options(r["active_ingredient_ids"])
        if not options:
            p.error(w, "active_ingredient_ids ว่าง")
        for opt in options:
            check_ais(w, opt)
        out_rot.append({"target_type": r["target_type"], "target_id": r["target_id"],
                        "step": step, "role": r["role"], "moa_group_code": r["moa_group_code"],
                        "ai_options": options, "basis_pest_ids": check_basis(w, r["basis_pest_ids"]),
                        "inferred_for_group": flag01(r["inferred_for_group"],
                                                     w + " inferred_for_group", p),
                        "reason_th": r["reason_th"], "source_ids": check_sources(w, r["source_ids"]),
                        "verification_status": r["verification_status"]})
    for key, st in steps.items():
        if sorted(st) != list(range(1, len(st) + 1)):
            p.error("rotation_sequences.csv", f"{key[1]}: step ต้องเป็น 1, 2, 3 ... ต่อกัน ได้ {sorted(st)}")
    out_rot.sort(key=lambda x: (x["target_type"], x["target_id"], x["role"] != "rotation",
                                x["step"] or 0))

    # Row key = (target_type, target_id, applies_to_active_ingredient_ids). Several rows per target are
    # allowed (e.g. powdery_mildew: sulfur 7, benomyl 10) as long as no active ingredient is claimed
    # twice and at most one row has an empty applies_to (= every other substance).
    out_int = []
    claimed: dict[tuple[str, str], set[str]] = {}
    catch_all: set[tuple[str, str]] = set()
    for r in intervals:
        w = f"spray_intervals.csv:{r['line']} ({r['target_id']})"
        check_target(w, r["target_type"], r["target_id"])
        tkey = (r["target_type"], r["target_id"])
        applies_ids = split_list(r["applies_to_active_ingredient_ids"])
        if not applies_ids:
            if tkey in catch_all:
                p.error(w, "เป้าหมายนี้มีแถวที่ applies_to ว่างมากกว่า 1 แถว")
            catch_all.add(tkey)
        dup = claimed.setdefault(tkey, set()) & set(applies_ids)
        if dup:
            p.error(w, f"สาร {sorted(dup)} อยู่ใน applies_to มากกว่า 1 แถวของเป้าหมายเดียวกัน")
        claimed[tkey] |= set(applies_ids)
        hint = r["hint_interval_text_th"]
        basis = r["interval_basis"]
        lo = opt_int(r["interval_days_min"], w + " interval_days_min", p, positive=True)
        hi = opt_int(r["interval_days_max"], w + " interval_days_max", p, positive=True)
        lc = opt_int(r["interval_days_lifecycle"], w + " interval_days_lifecycle", p, positive=True)
        if basis not in INTERVAL_BASES:
            p.error(w, f"interval_basis ต้องเป็น {sorted(INTERVAL_BASES)} ได้ '{basis}'")
        elif basis == "source" and lo is None:
            p.error(w, "interval_basis = source ต้องมี interval_days_min")
        elif basis == "user_setting" and (r["interval_days_min"] or r["interval_days_max"]):
            p.error(w, "interval_basis = user_setting ช่องระยะห่างต้องว่าง")
        if lo is not None and hi is not None and hi < lo:
            p.error(w, f"interval_days_max ({hi}) น้อยกว่า interval_days_min ({lo})")
        if hint and basis != "user_setting":
            p.error(w, "hint_interval_text_th ใช้ได้เฉพาะแถว interval_basis = user_setting")
        applies = applies_ids
        check_ais(w, applies)
        out_int.append({"target_type": r["target_type"], "target_id": r["target_id"],
                        "basis_pest_ids": check_basis(w, r["basis_pest_ids"]),
                        "inferred_for_group": flag01(r["inferred_for_group"],
                                                     w + " inferred_for_group", p),
                        "interval_days_min": lo, "interval_days_max": hi,
                        "interval_days_lifecycle": lc, "interval_basis": basis,
                        "applies_to_active_ingredient_ids": applies,
                        "sprays_per_outbreak_typical": r["sprays_per_outbreak_typical"] or None,
                        "timing_note_th": r["timing_note_th"],
                        # Q42: display-only hint under the user-setting field. Never an interval.
                        "hint_interval_text_th": hint or None,
                        "hint_source_ids": check_sources(w + " hint", r["hint_source_ids"]),
                        "source_ids": check_sources(w, r["source_ids"]),
                        "verification_status": r["verification_status"]})

    if p.errors:
        raise BuildFailed(p)

    built_at = built_at or _dt.datetime.now(_dt.timezone(_dt.timedelta(hours=7)))
    ref = {
        "ref_meta": {"schema_version": SCHEMA_VERSION,
                     "ref_version": f"{built_at:%Y-%m-%d}-{csv_fingerprint(data_dir)}",
                     "built_at": built_at.isoformat(timespec="seconds")},
        "active_ingredient": out_ai, "moa_group": out_moa, "product": out_prod,
        "pest": out_pest, "pest_window": sorted(windows.values(), key=lambda x: x["pest_id"]),
        "pest_stage_offset": out_stage, "visual_group": out_vg, "recommendation": out_rec,
        "disease_rule": out_dr, "tank_mix_warning": out_tm, "pest_identification": out_ident,
        "pest_image": out_img, "source": out_src, "rotation_sequence": out_rot,
        "spray_interval": out_int, "pest_non_chem": out_nonchem,
    }
    return ref, p


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--data", default=DEFAULT_DATA)
    ap.add_argument("--out", default=DEFAULT_OUT)
    ap.add_argument("--check", action="store_true", help="validate only, do not write")
    args = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        ref, problems = build(args.data)
    except BuildFailed as e:
        print(f"สร้างไม่สำเร็จ พบปัญหา {len(e.problems.errors)} ข้อ:")
        for msg in e.problems.errors:
            print("  ERROR", msg)
        for msg in e.problems.warnings:
            print("  WARN ", msg)
        return 1
    for msg in problems.warnings:
        print("  WARN ", msg)
    counts = {k: len(v) for k, v in ref.items() if isinstance(v, list)}
    print("ตรวจผ่าน", ref["ref_meta"]["ref_version"], json.dumps(counts, ensure_ascii=False))
    if not args.check:
        os.makedirs(os.path.dirname(args.out), exist_ok=True)
        with open(args.out, "w", encoding="utf-8", newline="\n") as f:
            json.dump(ref, f, ensure_ascii=False, indent=1)
            f.write("\n")
        print("เขียน", args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
