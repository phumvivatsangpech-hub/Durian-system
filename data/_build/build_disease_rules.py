# -*- coding: utf-8 -*-
"""Build data/disease_rules.csv (durian-expert, 2026-12-09).

Usage (from the project folder):  python data/_build/build_disease_rules.py data
Run after build_data.py: the FRAC groups of each disease are read from recommendations.csv
and active_ingredients.csv, so the rows follow the current recommendations.

One row per (disease, FRAC group recommended for that disease).
- Risk columns come from the DOA durian disease document (doa_disease_2562): the disease chapters
  (already in pests.csv) and the monthly calendar for the eastern region, PDF pages 55-73.
- max_consecutive_same_group / max_per_year: no durian value was found. Values come from FRAC and
  CropLife Australia guidance for banana (a tropical fruit), or FRAC general guidance. crop_basis
  says which crop the number belongs to. verification_status keeps the 3 allowed values; whether
  the value is a durian value is in crop_basis.
"""
import csv, io, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "data"
V = "ยืนยันจากแหล่งที่เปิดอ่าน"
C = "แหล่งข้อมูลขัดแย้งกัน"
M = "จากความจำ ยังไม่ได้ยืนยัน"
INF = "[อนุมาน]"
D62 = "doa_disease_2562"
FRAC26 = "frac_code_list_2026"
FBAN = "frac_banana_wg_2022"
CLAU = "croplife_au_banana_2026"
FPA = "frac_pa_rec_2020"

BANANA = "กล้วย (โรคใบจุดซิกาโทกา) ยังไม่ใช่ค่าของทุเรียน"
ALL = "ทุกพืช (คำแนะนำทั่วไป ไม่เจาะจงพืช) ยังไม่ใช่ค่าที่ทดสอบในทุเรียน"
DOA_GENERAL = ("กรมวิชาการเกษตร (2562) ให้หลีกเลี่ยงการใช้สารกลุ่มเดียวกันติดต่อกันเป็นเวลานาน โดยเฉพาะสารดูดซึม "
               "และไม่ผสมสารรหัส FRAC เดียวกันในถังเดียว แต่ไม่ได้กำหนดจำนวนครั้ง (PDF หน้า 49 บรรทัด 1249-1257)")
T12 = "doa_disease_2562 ตาราง การจัดการโรคทุเรียนรอบ 12 เดือน ภาคตะวันออก PDF หน้า 54 (เลขหน้าพิมพ์ 47) เปิดดูรูปแล้ว"
CAL = T12 + "; ปฏิทินรายเดือน PDF หน้า 55-73"
CAL_NOTE = ("risk_months_east ใช้ตารางรอบ 12 เดือนภาคตะวันออก (PDF หน้า 54) ซึ่งแยกภาคชัดเจน ตรวจจากรูปหน้า PDF เมื่อ 9 ธ.ค. 2569; "
            "หน้าปฏิทินรายเดือน มี.ค. ก.ย. ต.ค. (PDF หน้า 59 69 70) เป็นหน้าเดียวใช้ร่วมสองภาค เพราะทั้งสองภาคอยู่ระยะเดียวกันในเดือนนั้น "
            "(มี.ค. ระยะพัฒนาของผล ก.ย.-ต.ค. ระยะเตรียมต้น) ข้อความจึงไม่ได้ปนผิดภาค")

# disease_id: (risk_plant_stage, risk_weather, risk_months_east, risk_source_location)
RISK = {
    "phytophthora_root_foot_rot": ("ทุกระยะ รุนแรงช่วงฝนตกชุก",
        "ฝนตกชุก ความชื้นสูง น้ำท่วมขัง ดินเป็นกรดจัด (pH ประมาณ 4-4.5)",
        "ทุกเดือน (ม.ค.-ธ.ค.)", "บทโรครากเน่าโคนเน่า; " + T12 + " (อยู่ทั้ง 4 ช่วงของปี)"),
    "phytophthora_fruit_rot": ("ผลอ่อนถึงเก็บเกี่ยว พบมากช่วง 1 เดือนก่อนเก็บเกี่ยวและระหว่างบ่ม",
        "ฝนตกชุกหรือความชื้นสูงช่วงใกล้เก็บเกี่ยว แปลงที่มีรากเน่าโคนเน่ามาก ผลสัมผัสดิน",
        "พ.ค.-มิ.ย.", "บทโรคผลเน่า; " + T12 + " (คอลัมน์ พ.ค.-มิ.ย. ระยะผลแก่และเก็บเกี่ยว)"),
    "rhizoctonia_leaf_blight": ("ระยะใบอ่อน ช่วงฤดูฝน", "ความชื้นสูง ทรงพุ่มหนาทึบ ปุ๋ยไนโตรเจนสูง",
        "ก.ค.-ต.ค.", "บทโรคใบติด; " + T12 + " (คอลัมน์ ก.ค.-ต.ค.)"),
    "pink_disease": ("ทุกระยะ ฤดูฝน", "ความชื้นสูง กิ่งซ้อนทับหนาแน่น", "พ.ค.-ต.ค.",
        "บทโรคราสีชมพู; " + T12 + " (คอลัมน์ พ.ค.-มิ.ย. และ ก.ค.-ต.ค.) ข้อสังเกต: หน้าปฏิทินรายเดือนภาคตะวันออกกล่าวถึงเฉพาะ ก.ค.-ต.ค. (หน้า 65 67 69 70) "
        "| เจ้าของตัดสินใจ 9 ธ.ค. 2569: ใช้ พ.ค.-ต.ค. ตามตาราง 12 เดือน"),
    "powdery_mildew": ("ระยะดอกถึงผลแก่", "อากาศแห้งแล้งและเย็น สวนใกล้สวนยางหรือป่า",
        "พ.ย.-มิ.ย.",
        "บทโรคราแป้ง (พบมาก ก.พ.-เม.ย. ภาคตะวันออก); " + T12 + " (คอลัมน์ ม.ค.-เม.ย. และ พ.ย.-ธ.ค.) "
        "ข้อสังเกต: หน้าปฏิทินรายเดือนภาคตะวันออกกล่าวถึงราแป้งใน พ.ค. และ มิ.ย. ด้วย (หน้า 61 63) แต่ตาราง 12 เดือนไม่มี "
        "| เจ้าของตัดสินใจ 9 ธ.ค. 2569: รวม พ.ค.-มิ.ย. ด้วย (ใช้ค่าที่ปลอดภัยกว่าเมื่อแหล่งขัดกัน)"),
    "anthracnose": ("ระยะใบอ่อน ต้นกล้า และต้นขาดน้ำในฤดูแล้งขณะออกดอกติดผล",
        "พบได้ทั้งฤดูฝนและฤดูแล้ง พบมากฤดูแล้ง ต้นอ่อนแอหรือขาดน้ำ ไนโตรเจนมากเกิน",
        "ทุกเดือน (ม.ค.-ธ.ค.)", "บทโรคใบจุด ใบไหม้; " + T12 + " (หัวข้อ โรคใบจุด ใบไหม้ อยู่ทั้ง 4 ช่วงของปี)"),
    "phomopsis_leaf_spot": ("ต้นกล้าและต้นเล็กในแปลงเพาะชำ ระยะแตกใบอ่อน", "ความชื้นสะสม มีแมลงระบาด",
        "ไม่อยู่ในปฏิทินรายเดือน", "บทโรคใบจุดโฟมอปซิส"),
    "algal_leaf_spot": ("ทุกระยะ พบมากฤดูฝน", "ความชื้นสูง ปลูกชิด ทรงพุ่มแน่นทึบ", "ก.ค.-ต.ค.",
        "บทโรคใบจุดสาหร่าย; " + T12 + " (คอลัมน์ ก.ค.-ต.ค. ชื่อในตาราง โรคใบจุดสนิม)"),
    "sooty_mold": ("ทุกระยะ เมื่อมีเพลี้ยแป้ง เพลี้ยหอย หรือเพลี้ยไก่แจ้ระบาด", "ความชื้นสูง ทรงพุ่มแน่นทึบ", "ก.ค.-ต.ค.",
        "บทโรคราดำ; " + T12 + " (คอลัมน์ ก.ค.-ต.ค.)"),
    "fusarium_dieback": ("ไม่ระบุในแหล่ง", "อากาศชื้นมาก (กรมวิชาการเกษตร); เชื้อเจริญดี 25-30 องศาเซลเซียส ในห้องปฏิบัติการ (งานวิจัย)",
        "ไม่อยู่ในปฏิทินรายเดือน", "บทโรคกิ่งแห้ง; ดู pests.csv แถว fusarium_dieback"),
}

# FRAC group: (max_consecutive, max_per_year, crop_basis, sources, location, status, notes)
RULE = {
    "1": ("1", "3", BANANA, [FBAN, FRAC26], "FRAC Banana WG 2022 หัวข้อ 2.2.6 PDF หน้า 10", V,
          "FRAC (กล้วย): ใช้ผสมกับสารกลุ่มอื่นเท่านั้น สลับกลุ่ม ห้ามพ่นติดกัน สูงสุด 3 ครั้งต่อปีและไม่เกิน 33% ของจำนวนครั้งที่พ่น "
          "เว้นช่วงไม่ใช้กลุ่มนี้อย่างน้อย 3 เดือน; FRAC 2026 จัดเป็นกลุ่มเสี่ยงดื้อสูง"),
    "3": ("1", "6-8", BANANA, [FBAN, CLAU], "FRAC Banana WG 2022 หัวข้อ 2.2.1 PDF หน้า 8-9; CropLife Australia 2026 PDF หน้า 1-2 (เลขหน้าพิมพ์ 18-19)", C,
          "ขัดกัน: FRAC (กล้วย) ให้ใช้สลับกับกลุ่มอื่น ถ้าทำได้เว้น 2 รอบขึ้นไป สูงสุด 8 ครั้งต่อปีและไม่เกิน 50% แต่ไม่ได้เขียนจำนวนครั้งติดกันเป็นตัวเลข; "
          "CropLife Australia (กล้วย 2026) ให้พ่นติดกันได้ไม่เกิน 2 ครั้ง และไม่เกิน 6 ครั้งใน 12 เดือน; ใส่ 1 ครั้งตามค่าที่เข้มกว่า " + INF + " | เจ้าของตัดสินใจ 9 ธ.ค. 2569: ค่าที่แอปใช้คือ 1 (ห้ามพ่นกลุ่ม FRAC 3 ติดกัน)"),
    "4": ("2", "2-4", ALL, [FPA, D62], "หน้าเว็บ FRAC Recommendations for Phenylamides (ปรับปรุง มี.ค. 2020)", V,
          "FRAC: 2-4 ครั้งต่อพืชต่อปี ติดกันไม่เกิน 2 ครั้ง ระยะห่างไม่เกิน 14 วัน พ่นทางใบควรใช้สูตรผสมสำเร็จกับสารกลุ่มอื่น "
          "ใช้แบบป้องกัน ไม่ใช่รักษาหรือกำจัด และไม่ใช้ราดดินเพื่อโรคทางใบ; ข้อสังเกต: กรมวิชาการเกษตร (2562) แนะนำเมทาแลกซิลทาแผลและราดดินเมื่อพบโรค "
          "และเตือนไม่ให้พ่นหรือราดป้องกันต้นปกติเป็นประจำ ซึ่งต่างจากแนวคิดของ FRAC ที่ให้ใช้แบบป้องกัน; "
          "เจ้าของตัดสินใจ 9 ธ.ค. 2569 ให้แอปแสดงข้อความตามกรมวิชาการเกษตร (ช่อง app_message_th)"),
    "7": ("1", "3-4", BANANA, [FBAN, CLAU], "FRAC Banana WG 2022 หัวข้อ 2.2.8 PDF หน้า 11; CropLife Australia 2026 PDF หน้า 1-2 (เลขหน้าพิมพ์ 18-19)", C,
          "ทั้งสองแหล่งห้ามพ่นติดกัน (ค่า 1 ตรงกัน) ขัดกันเรื่องจำนวนครั้งต่อปี: FRAC (กล้วย) สูงสุด 3 ครั้งและไม่เกิน 33%; "
          "CropLife Australia สูงสุด 4 ครั้งใน 12 เดือน ต้องผสมกับสารกลุ่มอื่น และคั่นด้วยสารกลุ่มอื่นอย่างน้อย 2 ครั้ง"),
    "11": ("1", "2-4", BANANA, [FBAN, CLAU], "FRAC Banana WG 2022 หัวข้อ 2.2.3 PDF หน้า 9; CropLife Australia 2026 PDF หน้า 1-2 (เลขหน้าพิมพ์ 18-19)", C,
           "ทั้งสองแหล่งห้ามพ่นติดกัน (ค่า 1 ตรงกัน) ขัดกันเรื่องจำนวนครั้งต่อปี: FRAC (กล้วย) สูงสุด 3 ครั้ง ไม่เกิน 33% เว้นช่วงไม่ใช้กลุ่มนี้ 3 เดือน; "
           "CropLife Australia สูงสุด 2 ครั้งใน 12 เดือน (เขตชื้นทางเหนือรัฐควีนส์แลนด์) หรือ 4 ครั้ง (พื้นที่อื่น นับรวมกลุ่ม 7) ต้องผสมกับสารกลุ่มอื่น "
           "และคั่นด้วยสารกลุ่มอื่นอย่างน้อย 2 ครั้ง; FRAC 2026 จัดเป็นกลุ่มเสี่ยงดื้อสูง"),
    "M 01": ("", "", ALL, [FRAC26], "FRAC Code List 2026 PDF หน้า 15 (กลุ่ม M)", V,
             "FRAC 2026: กลุ่ม M ถือว่าเสี่ยงต่ำ ไม่พบสัญญาณการดื้อ ไม่พบเพดานจำนวนครั้งติดกันในแหล่งที่ตรวจ แอปไม่ต้องบังคับสลับกลุ่มเพื่อกันดื้อ "
             "แต่ยังต้องดูฉลาก ระยะเก็บเกี่ยว และพิษต่อพืช (ดู tank_mix_warnings.csv)"),
    "M 02": ("", "", ALL, [FRAC26], "FRAC Code List 2026 PDF หน้า 15 (กลุ่ม M)", V,
             "FRAC 2026: กลุ่ม M ถือว่าเสี่ยงต่ำ ไม่พบเพดานจำนวนครั้งติดกัน; ระวังใช้ร่วมหรือใกล้กับน้ำมัน (ดู tank_mix_warnings.csv)"),
    "M 03": ("", "", ALL, [FRAC26], "FRAC Code List 2026 PDF หน้า 15 (กลุ่ม M)", V,
             "FRAC 2026: กลุ่ม M ถือว่าเสี่ยงต่ำ ไม่พบเพดานจำนวนครั้งติดกัน; แมนโคเซบมีปัญหาตลาดส่งออก (ดู active_ingredients.csv)"),
    "P 07": ("", "", ALL, [FRAC26], "FRAC Code List 2026 PDF หน้า 13 (P 07)", V,
             "FRAC 2026: เสี่ยงต่ำ มีรายงานการดื้อไม่กี่กรณีในเชื้อไม่กี่ชนิด ไม่พบเพดานจำนวนครั้งติดกันในแหล่งที่ตรวจ"),
    "BM 02": ("", "", "", [], "", M,
              "ไม่พบแหล่งที่กำหนดเพดานจำนวนครั้งสำหรับชีวภัณฑ์ (ยังไม่ได้อ่านหมายเหตุ BM 02 ใน FRAC 2026 อย่างละเอียด) ชีวภัณฑ์ห้ามผสมกับสารเคมีในถัง"),
}

# Message the app shows uncle when this FRAC group is chosen (owner decision 2026-12-09).
MSG = {
    "4": ("เมทาแลกซิล: ใช้ทาแผลหรือราดดินเมื่อเจอโรคแล้ว อย่าใช้ฉีดกันไว้เป็นประจำ เพราะเชื้อจะดื้อยาเร็ว",
          "doa_disease_2562 PDF หน้า 22 บรรทัด 549-555 (disease2562.txt): การพ่นหรือราดดินทุก 6 เดือนหรือ 1 ปีเพื่อป้องกันโรคในต้นปกติ "
          "สิ้นเปลือง และเชื้อในดินที่สัมผัสสารบ่อยมีโอกาสพัฒนาสายพันธุ์ที่ดื้อสาร"),
}

COLS = ["disease_id", "risk_plant_stage", "risk_weather", "risk_months_east", "frac_group", "active_ingredient_ids",
        "max_consecutive_same_group", "max_per_year", "crop_basis", "source_ids", "source_location", "verification_status", "notes",
        "app_message_th"]

def gkey(g):
    order = ["1", "3", "4", "7", "11", "M 01", "M 02", "M 03", "P 07", "BM 02"]
    return order.index(g) if g in order else 99

def main():
    rd = lambda n: list(csv.DictReader(io.open(os.path.join(OUT, n), encoding="utf-8-sig")))
    ai = {x["id"]: x for x in rd("active_ingredients.csv")}
    pests = [x for x in rd("pests.csv") if x["type"] == "โรค"]
    srcs = {x["id"] for x in rd("sources.csv")}
    groups = {}
    for r in rd("recommendations.csv"):
        for a in r["active_ingredient_id"].split("+"):
            g = ai[a]["moa_group_code"] if ai[a]["moa_system"] == "FRAC" else ""
            if ai[a]["moa_system"] == "FRAC" or ai[a]["type"] == "ชีวภัณฑ์":
                groups.setdefault(r["pest_id"], {}).setdefault(g, set()).add(a)
    rows = []
    for p in pests:
        pid = p["id"]
        stage, weather, months, rloc = RISK[pid]
        for g in sorted(groups.get(pid, {}), key=gkey):
            ais = sorted(groups[pid][g])
            if g == "":  # luminous mushroom: no FRAC code
                rows.append([pid, stage, weather, months, "", ";".join(ais), "", "", "", D62, rloc, M,
                             "ไม่มีรหัส FRAC (ก้อนเชื้อเห็ดเรืองแสง ไม่ระบุชนิด) ไม่พบเพดานจำนวนครั้ง; " + CAL_NOTE, ""])
                continue
            mc, my, crop, s, loc, ver, note = RULE[g]
            if "-" in my:  # owner decision 2026-12-09: a range means the app uses the low end
                note = note + " | max_per_year ในแหล่งเป็นช่วง " + my + " เจ้าของตัดสินใจ 9 ธ.ค. 2569 ให้แอปใช้ค่าต่ำสุด"
                my = my.split("-")[0]
            sid = [D62] + [x for x in s if x != D62]
            msg, mloc = MSG.get(g, ("", ""))
            if msg and D62 not in sid:
                sid.append(D62)
            rows.append([pid, stage, weather, months, g, ";".join(ais), mc, my, crop, ";".join(sid),
                         "ช่วงเสี่ยง: " + rloc + (" | เพดาน: " + loc if loc else "") + (" | ข้อความ: " + mloc if mloc else ""), ver,
                         note + " | " + DOA_GENERAL + " | " + CAL_NOTE, msg])
    with io.open(os.path.join(OUT, "disease_rules.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, lineterminator="\r\n"); w.writerow(COLS)
        for row in rows:
            assert len(row) == len(COLS)
            assert row[11] in (V, C, M)
            for s in filter(None, row[9].split(";")):
                assert s in srcs, s
            w.writerow(row)
    print("disease_rules.csv", len(rows), "rows,", len({r[0] for r in rows}), "diseases")

if __name__ == "__main__":
    main()
