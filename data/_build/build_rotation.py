# -*- coding: utf-8 -*-
"""Build data/rotation_sequences.csv (durian-expert, 2026-12-11).

Usage (from the project folder):  python data/_build/build_rotation.py data

Suggested order of mode-of-action groups to rotate, per target:
  - insects and mites: one target per visual_group in pests.csv (pest_group)
  - diseases: one target per disease_id (disease)
Owner decision 11 Dec 2569: the app plans 3 generations ahead for insects and mites (same group at most
3 times per generation, then skip that group for the whole next generation); diseases are planned spray
by spray using max_consecutive_same_group in disease_rules.csv.

Only active ingredients that recommendations.csv lists for a pest of the target are used. The groups
come from active_ingredients.csv. The ORDER below is the author's judgement (no source gives an order
for durian), so every row of a target with 2 or more groups is "จากความจำ ยังไม่ได้ยืนยัน".
Mixture products (active_ingredient_id containing "+") are not a step of their own: they count as a
use of every group they contain; they are listed in the notes of every row whose group is in the mixture.

Owner decisions 11 Dec 2569 (rev. 2):
  - active_ingredient_ids: ";" separates alternatives (pick one); "+" only inside a mixture product.
  - basis_pest_ids = pests of the target that the DOA source actually recommends this group for;
    inferred_for_group = 1 when the target's visual_group holds other pests the DOA did not name
    (the app shows "อ้างอิงจากชนิดใกล้เคียง" for those pests).
  - role: rotation (has a step) / supplementary (step empty, "ใช้เสริมได้ต่อเนื่อง", not counted in
    rotation). Only FRAC BM 02 microbes (Trichoderma, Bacillus subtilis) are supplementary.
Also writes data/spray_intervals.csv: one row per target, interval between sprays from opened sources (DOA
documents and one provincial warning sheet), plus a life-cycle value for pest groups (see SI_COLS notes).
"""
import csv, io, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "data"

V = "ยืนยันจากแหล่งที่เปิดอ่าน"
C = "แหล่งข้อมูลขัดแย้งกัน"
M = "จากความจำ ยังไม่ได้ยืนยัน"
INF = "[อนุมาน]"
IRAC = "irac_moa_v11_5_2026"
FRAC = "frac_code_list_2026"
ONE_GROUP = "มีกลุ่มเดียว สลับไม่ได้ ใช้ไม่เกินกติกาแล้วต้องใช้วิธีไม่ใช้สาร"

COLS = ["target_type", "target_id", "step", "role", "moa_group_code", "active_ingredient_ids",
        "basis_pest_ids", "inferred_for_group", "reason_th", "source_ids", "verification_status", "notes"]
SUPPLEMENTARY = {"BM 02"}  # owner decision 11 Dec 2569: microbes are used alongside, not rotated
R_SUPP = "ใช้เสริมได้ต่อเนื่อง ไม่นับในการสลับกลุ่ม"

# ---- spray_intervals.csv ----------------------------------------------------------------------
# Only numbers written in the DOA documents in data/_build/source_text/ (page = PDF page of the .txt
# "===== PAGE n" marker, line = line in the .txt). Empty number = no source gives one. Do not guess.
# Owner decisions 11 Dec 2569: sprays_per_generation_typical renamed sprays_per_outbreak_typical (the sources
# count sprays per outbreak or per season, not per generation; the 3-per-generation rule is separate).
# interval_days_lifecycle (pest groups only) = ceil(W / 3), W = largest rotation_window_days (pest_life_cycle.csv,
# stage generation, is_app_value 1) among the pests of the visual_group. Basis, doa_safe_2566 PDF หน้า 234-236:
# the life cycle sets the spray rounds (บรรทัด 25992-25995), one group at most 3 times per generation then switch
# (บรรทัด 25981-25983, 26034-26036), interval within the window = how long the product keeps working
# (บรรทัด 26001-26025, 26058-26061: fipronil works 7-12 days -> spray every 7; abamectin 5 days -> every 5),
# an acaricide working longer than the generation is used once per window (บรรทัด 26098-26102).
# ceil(W/3) is the shortest spacing that keeps a group at <= 3 sprays in W days [อนุมาน, arithmetic of the rule];
# the DOA thrips example (W 14, abamectin every 5 days, 3 times) gives the same 5.
# interval_basis: source (interval_days_min from a source) / lifecycle_formula / user_setting (no value at all).
# applies_to_active_ingredient_ids (owner decision 11 Dec 2569): ";" list of active_ingredients.csv ids the
# interval_days_min/max apply to; empty = every substance of the target. Other substances of the target then
# have no source interval (app falls back to interval_days_lifecycle, else user/label setting).
SI_COLS = ["target_type", "target_id", "basis_pest_ids", "inferred_for_group", "interval_days_min",
           "interval_days_max", "interval_days_lifecycle", "interval_basis", "applies_to_active_ingredient_ids",
           "sprays_per_outbreak_typical",
           "timing_note_th", "source_ids", "source_location", "verification_status", "notes",
           "hint_interval_text_th", "hint_source_ids", "v2_interval_days_by_moa_group"]
# Owner "ใช่ทั้งหมด" Q38, Q41, Q42 (11 Dec 2569, docs/research/interval-gaps-research.md):
# - Row key is (target_type, target_id, applies_to_active_ingredient_ids). A target may have more than one row only
#   when every row of it lists its substances in applies_to_active_ingredient_ids and the lists do not overlap
#   (powdery_mildew: sulfur 7 days, benomyl 10 days). Substances of the target in no row have no source interval.
# - hint_interval_text_th / hint_source_ids (Q42): only on interval_basis = user_setting rows. Text the app may show
#   beside the user's own setting; values come from other crops or related diseases, never used as an interval.
#   interval_days_min/max stay empty. hint_source_ids are separate from source_ids (those back the row itself).
# - v2_interval_days_by_moa_group (Q41): kept for app version 2, version 1 must not read it (v1 uses
#   interval_days_min). Format "group=days" joined by ";" ; a mixture product is written "4+3" (all its groups).
NOT_FOUND = "เปิดอ่านส่วนการป้องกันกำจัดแล้ว ไม่พบระยะห่างระหว่างการพ่น จึงเว้นว่าง"
SEARCHED = ("ค้นเพิ่ม 11 ธ.ค. 2569 (doa_safe_2566 ทุกพืช, doa_oard8_2563 หน้า 51-61, เอกสารเตือนภัย สวพ.2 และ opsmoac, "
            "ฉลากและคำแนะนำต่างประเทศ) ไม่พบตัวเลขที่ใช้ได้ แอปให้ผู้ใช้ตั้งเองหรือตามฉลาก")
LC_RULE = ("สูตรวงจรชีวิต: interval_days_lifecycle = ceil(W/3) W = rotation_window_days สูงสุดของชนิดในกลุ่มภาพ (W=%s วัน) "
           "คือระยะห่างสั้นสุดที่กลุ่มเดียวกันไม่เกิน 3 ครั้งต่อรุ่น [อนุมาน คิดจากกติกาของ doa_safe_2566 หน้า 234-235]; "
           "ถ้าสารได้ผลนานกว่า W ใช้ 1 ครั้งต่อรอบ (หน้า 236)")
S66 = "doa_safe_2566"
S66P = "หลักการ safe2566 PDF หน้า 234-236 บรรทัด 25981-25995, 26001-26061, 26098-26102"
# target_id -> active_ingredients.csv ids the source interval is limited to (missing = all substances)
APPLIES_TO = {
    "powdery_mildew": ["sulfur"],  # "ทุก 7 วัน" printed on the sulphur line only (see notes); not carbendazim/benomyl
}
# extra rows of a target, each limited to its own substances (Q38): target_id -> [(applies, INTERVAL-style tuple)]
EXTRA_ROWS = {
    "powdery_mildew": [(["benomyl"], ("10", "10", "", "สารดูดซึม (เบโนมิล) พ่นห่าง 10 วัน",
        "reuveni2018_cropprot;perez2017_pab",
        "Reuveni et al. 2018 บทคัดย่อ (AGRIS); Pérez-Rodríguez et al. 2017 หน้า 716",
        C, "คำตัดสินเจ้าของ Q38 11 ธ.ค. 2569: สารดูดซึมสำหรับราแป้ง 10 วัน ใส่เฉพาะเบโนมิล (FRAC 1) เพราะเป็นสารดูดซึมตัวเดียวในคำแนะนำราแป้งของ "
           "recommendations.csv; แหล่งข้อมูลขัดแย้งกัน ทั้งสองเป็นงานวิจัยราแป้งมะม่วง (ต่างพืช): Reuveni et al. (2018 อิสราเอล อ่านเฉพาะบทคัดย่อ) "
           "พบว่าพ่นสารดูดซึมกลุ่ม DMI ทุก 10 วันคุมโรคได้ดีกว่าทุก 14 วันที่ชาวสวนใช้; Pérez-Rodríguez et al. (2017 เม็กซิโก) กำหนดระยะป้องกัน 15 วัน "
           "ให้สารดูดซึม (azoxystrobin, myclobutanil) และ 7 วันให้สารสัมผัสหลายตำแหน่ง (เป็นค่าที่กำหนดในแผนการทดลอง ไม่ใช่ค่าที่วัด) ใช้ 10 (สั้นกว่า); "
           + INF + " ทั้งสองงานไม่ได้ทดสอบเบโนมิล การใช้ 10 วันกับเบโนมิลเป็นการอนุมานว่าเป็นสารดูดซึมเหมือนกัน; "
           "FRAC 1 เสี่ยงดื้อสูง ไม่ใช้ติดกัน ให้สลับกับกำมะถัน (M 02)")),
    ],
}
# Q42: hints for user_setting rows (target_id -> (text, source_ids)); pink_disease: none found, left empty
HINT = {
    "phomopsis_leaf_spot": ("พืชอื่นใช้ 7–10 วัน (ยังไม่มีข้อมูลในทุเรียน)", "doa_ew_rayong_2569a;vn_ppd_tbkt_2021"),
    "algal_leaf_spot": ("พืชอื่นใช้ 7–28 วัน ตามฉลาก (ยังไม่มีข้อมูลในทุเรียน)", "ir4_algal_2019;ufifas_pp344_2018"),
    "sooty_mold": ("ลองกองใช้ 14 วันเมื่อพ่นสารป้องกันโรค (ยังไม่มีข้อมูลในทุเรียน) หลักคือคุมแมลงต้นเหตุ", "doa_ew_chonburi_2569"),
    "fusarium_dieback": ("ทุเรียนเวียดนาม โรคกิ่งแห้งเชื้ออื่น พ่น 2 ครั้ง ห่าง 7–10 วัน (ยังไม่มีข้อมูลในไทย)", "vn_ppd_tbkt_2021"),
}
HINT_NOTE = {
    "phomopsis_leaf_spot": "hint (Q42): (1) doa_ew_rayong_2569a PDF หน้า 7 โรคใบจุดมังคุด (Pestalotiopsis flagisetula) คาร์เบนดาซิม แมนโคเซบ หรือคอปเปอร์ออกซีคลอไรด์ "
                           "พ่นทุก 7-10 วัน; (2) vn_ppd_tbkt_2021 PDF หน้า 4-5 โรคกิ่งแห้งยอดแห้งทุเรียน (Diaporthe durionigena สกุลเดียวกับ Phomopsis) พ่น 2 ครั้ง ห่าง 7-10 วัน; "
                           "ไม่ใช่โรคนี้ในทุเรียนทั้งคู่ จึงไม่ใส่เป็นระยะห่าง",
    "algal_leaf_spot": "hint (Q42): ir4_algal_2019 หน้า 7-9 การทดลองบนแมกโนเลีย พ่นคอปเปอร์ออกซีคลอไรด์ห่าง 7 วัน 3 ครั้ง; ufifas_pp344_2018 หน้า 3 บลูเบอร์รี "
                       "ระยะพ่นซ้ำ 7-28 วันตามฉลาก พ่นถี่ขึ้นเมื่ออากาศเหมาะต่อโรค; ต่างพืช ต่างประเทศ จึงไม่ใส่เป็นระยะห่าง",
    "sooty_mold": "hint (Q42): doa_ew_chonburi_2569 PDF หน้า 6 ราดำลองกอง เบโนมิล 50% WP บนช่อผล ทุก 14 วัน หลังล้างคราบราด้วยน้ำ; ต่างพืช แหล่งเดียว",
    "fusarium_dieback": "hint (Q42): vn_ppd_tbkt_2021 PDF หน้า 4-5 กิ่งแห้งยอดแห้งทุเรียน (Diaporthe durionigena, Lasiodiplodia theobromae, Colletotrichum sp.) "
                        "เฮกซะโคนาโซล หรือ dimethomorph+mancozeb พ่น 2 ครั้ง ห่าง 7-10 วัน; เชื้อต่างจาก Fusarium solani ที่ไทยรายงาน",
}
# Q41: leafhopper intervals by group for app version 2 (doa_safe_2566 PDF หน้า 94-95 บรรทัด 10035-10133, durian table)
V2_BY_GROUP = {"เพลี้ยจักจั่น": "29=14;16=10;9=10;4=7;4+3=7"}
V2_NOTE = ("v2_interval_days_by_moa_group (Q41 เก็บไว้ใช้รุ่น 2 แอปรุ่น 1 ใช้ interval_days_min = 7 ค่าเดียว): ระยะที่สารยังได้ผลในตารางทุเรียน "
           "ฟลอนิคามิด (29) 14 วัน บรรทัด 10035-10047; บูโพรเฟซิน (16) 10 วัน บรรทัด 10049-10060; ไพมีโทรซีน (9B) 10 วัน บรรทัด 10062-10073; "
           "โคลไทอะนิดิน (4A) 7 วัน บรรทัด 10076-10088; ไทอะมีทอกแซม+แลมบ์ดา-ไซฮาโลทริน (4A+3A สูตรผสม) 7 วัน บรรทัด 10115-10133; "
           "สาร 4A อื่น (อิมิดาโคลพริด ไดโนทีฟูแรน ไทอะมีทอกแซมเดี่ยว) ไม่มีค่าทุเรียน ใช้ 7 ตามกลุ่ม 4 " + INF)
# target_id -> (min, max, sprays, timing_note_th, source_ids, source_location, status, notes)
INTERVAL = {
    "หนอนเจาะเมล็ด": ("7", "7", "", "พ่นทุก 7 วัน เริ่มเมื่อผลอายุ 6 สัปดาห์",
        "doa_insect_2562;doa_safe_2566",
        "insect2562 PDF หน้า 21 บรรทัด 645-647, 658-662; safe2566 PDF หน้า 93-94 บรรทัด 9867-9950 (ตารางทุเรียน แถวหนอนเจาะเมล็ด)",
        V, "2562: พ่นห่างกันครั้งละ 1 สัปดาห์ เริ่มเมื่อผลอายุ 6 สัปดาห์ แล้วห่อผลเมื่ออายุ 10 สัปดาห์; "
           "2566 ไม่ได้ให้ระยะห่าง บอกเพียงพ่นช่วงผลอายุ 1 เดือนครึ่งถึง 2 เดือนครึ่งแล้วห่อผล "
           "และพ่นทันทีเมื่อพบผีเสื้อในกับดักแสงไฟ (คาร์บาริล); ไม่มีแหล่งระบุจำนวนครั้ง จึงเว้นว่าง"),
    "เพลี้ยไก่แจ้": ("14", "14", "2", "พ่นเมื่อสำรวจพบช่วงแตกใบอ่อน",
        "doa_insect_2562;doa_safe_2566",
        "insect2562 PDF หน้า 26 บรรทัด 781-788; safe2566 PDF หน้า 93 (ตารางทุเรียน แถวเพลี้ยไก่แจ้)",
        C, "2566: พ่น 2 ครั้ง ห่างกัน 14 วัน เมื่อสำรวจพบช่วงแตกยอดอ่อน (สำรวจ 10-25% ของต้น ต้นละ 5 ยอด); "
           "2562: พ่นทุก 7-10 วันในช่วงระยะแตกใบอ่อน เมื่อระบาดมาก; สองฉบับให้ระยะห่างต่างกัน "
           "คำตัดสินเจ้าของ (Q22, 11 ธ.ค. 2569): ใช้ 14 วันตามฉบับ 2566 (min = max = 14) ฉบับ 2562 ให้ 7-10 วัน ไม่ใช้; จำนวน 2 ครั้งเป็นต่อการพบระบาดหนึ่งครั้ง (2566) ต้นฉบับไม่ได้เขียนว่าต่อรุ่น"),
    "หนอนเจาะผล": ("20", "20", "3-4", "แหล่งที่ระบาด พ่นหลังติดผล 1 เดือน",
        "doa_safe_2566", "safe2566 PDF หน้า 95 (ตารางทุเรียน แถวหนอนเจาะผล)",
        V, "2566: ในแหล่งที่มีการระบาด พ่นหลังจากทุเรียนติดผลแล้ว 1 เดือน พ่น 3-4 ครั้ง ทุก 20 วัน; "
           "จำนวน 3-4 ครั้งเป็นต่อฤดูติดผล ต้นฉบับไม่ได้เขียนว่าต่อรุ่น"),
    "เพลี้ยแป้ง": ("7", "7", "2-3", "พ่นเมื่อพบการระบาด ซ้ำ 1-2 ครั้ง ห่างกัน 7 วัน",
        "doa_insect_2562;doa_safe_2566",
        "safe2566 PDF หน้า 107 บรรทัด 11850-11865 (มังคุด เพลี้ยแป้งมังคุด); หน้า 109 บรรทัด 12012-12027 (มะละกอ); "
        "หน้า 92 บรรทัด 9683-9702 (แก้วมังกร); insect2562 PDF หน้า 31-34 และ safe2566 หน้า 93-95 (ทุเรียน ไม่มีระยะห่าง)",
        V, "ไม่มีตัวเลขสำหรับทุเรียน ค่ามาจากพืชอื่นในเอกสารเดียวกัน: มังคุด (Pseudococcus cryptus คาร์บาริล 1A) "
           "พ่นเมื่อพบที่ผล และพ่นซ้ำ 1-2 ครั้ง ห่างกัน 1 สัปดาห์; มะละกอ (Paracoccus marginatus กลุ่ม 4A) "
           "และแก้วมังกร (Dysmicoccus neobrevipes 4A) พ่นอย่างน้อย 2 ครั้ง ห่างกัน 7 วัน; ทั้ง 3 พืชให้ 7 วันตรงกัน "
           "เป็นชนิดเพลี้ยแป้งต่างจากในทุเรียน; จำนวน 2-3 ครั้งเป็นต่อการพบระบาด ไม่ใช่ต่อรุ่น"),
    "เพลี้ยไฟ": ("7", "7", "3", "พ่นเมื่อเพลี้ยไฟเกิน 1 ตัวต่อยอด ช่อ หรือผล ห่างกัน 7 วัน",
        "doa_insect_2562;doa_safe_2566",
        "safe2566 PDF หน้า 107 บรรทัด 11776-11801 (มังคุด); หน้า 235 บรรทัด 26058-26059 (ตัวอย่างฟิโพรนิล); "
        "หน้า 105 บรรทัด 11497-11549 (มะม่วง); insect2562 PDF หน้า 37 บรรทัด 1088, 1116-1123; safe2566 หน้า 94 (ทุเรียน)",
        V, "ตารางทุเรียนไม่มีระยะห่าง ค่ามาจากเพลี้ยไฟชนิดเดียวกัน (Scirtothrips dorsalis) ในมังคุด: พ่นครั้งแรกก่อนดอกบาน "
           "1 สัปดาห์ ซ้ำอีก 2 ครั้งขณะดอกบานและหลังดอกบาน 1 สัปดาห์ (อิมิดาโคลพริด 4A กลุ่มเดียวกับทุเรียน) "
           "[อนุมาน] ระยะ 7 วันอ่านจากลำดับ 1 สัปดาห์ก่อนบาน-บาน-1 สัปดาห์หลังบาน; ตัวอย่างการออกแบบในกล้วยไม้ "
           "(เพลี้ยไฟฝ้าย ต่างชนิด) ฟิโพรนิลได้ผล 7-12 วัน ให้พ่นทุก 7 วัน (กลุ่ม 2 ตรงกับทุเรียน); "
           "มะม่วง (S. dorsalis) ใช้รอบหมุนเวียนกลุ่มทุก 14 วัน สารได้ผล 5-7 วัน (สไปนีโทแรม) 5 วัน (คลอร์ฟีนาเพอร์ อะบาเมกติน) "
           "แต่กลุ่ม 5 13 6 ไม่อยู่ในลำดับของทุเรียน; จำนวน 3 ครั้งเป็นต่อช่วงดอก ไม่ใช่ต่อรุ่น; "
           "สำรวจทุก 7 วัน (2562) เป็นรอบสำรวจ; พ่นช่วงดอกบานด้วยกลุ่ม 4 เป็นพิษร้ายแรงต่อผึ้ง"),
    "ด้วงหนวดยาวเจาะลำต้น": ("14", "14", "2", "พ่นลำต้นและกิ่งใหญ่ในแหล่งระบาดรุนแรง",
        "doa_safe_2566", "safe2566 PDF หน้า 95 (ตารางทุเรียน แถวหนอนด้วงหนวดยาวเจาะลำต้น)",
        V, "2566: พ่นให้โชกเฉพาะลำต้นตั้งแต่โคนถึงยอดและกิ่งขนาดใหญ่ พ่น 2 ครั้ง ห่างกัน 2 สัปดาห์ "
           "(เขียนไว้ในแถวไทอะมีทอกแซม/แลมบ์ดา-ไซฮาโลทริน [อนุมาน] ใช้กับสารอื่นในแถวเดียวกันด้วย); "
           "จำนวน 2 ครั้งต่อการพ่นหนึ่งรอบ ต้นฉบับไม่ได้เขียนว่าต่อรุ่น"),
    "เพลี้ยหอย": ("7", "7", "2", "พ่นเมื่อพบการระบาด ติดต่อกันอย่างน้อย 2 ครั้ง",
        "doa_safe_2566", "safe2566 PDF หน้า 94 (ตารางทุเรียน แถวเพลี้ยหอยเกล็ดทุเรียน)",
        V, "2566: พ่นเมื่อพบการระบาด พ่นทุก 7 วัน ติดต่อกันอย่างน้อย 2 ครั้ง (แถวไดโนทีฟูแรน); "
           "ต้นฉบับเขียน \"อย่างน้อย 2 ครั้ง\" ไม่ได้เขียนว่าต่อรุ่น"),
    "เพลี้ยจักจั่น": ("7", "7", "", "พ่นเมื่อพบการระบาด ทุก 7 วัน (ค่าเดียว รุ่นแรก)",
        "doa_safe_2566",
        "safe2566 PDF หน้า 94-95 บรรทัด 10030-10133 (ตารางทุเรียน แถวเพลี้ยจักจั่นฝอยทุเรียน); หน้า 235 บรรทัด 26001, 26058-26061",
        V, "ไม่มีประโยค \"พ่นทุก X วัน\" ตารางทุเรียนให้ระยะที่สารยังได้ผล: ฟลอนิคามิด (29) 14 วัน บูโพรเฟซิน (16) 10 วัน "
           "ไพมีโทรซีน (9B) 10 วัน โคลไทอะนิดิน (4A) 7 วัน ไทอะมีทอกแซม/แลมบ์ดา-ไซฮาโลทริน 7 วัน; หลักการออกแบบของเอกสารเดียวกัน "
           "(หน้า 235) ให้ใช้ระยะที่สารได้ผลเป็นรอบพ่น เช่น ได้ผล 7-12 วัน ให้พ่นทุก 7 วัน [อนุมาน] นำหลักการนี้มาใช้กับตัวเลขของทุเรียน "
           "ได้ 7-14 วัน แยกตามกลุ่ม: 4 = 7, 9 = 10, 16 = 10, 29 = 14 (เมื่อเปลี่ยนกลุ่ม ใช้ระยะของกลุ่มที่เพิ่งพ่น); "
           "คำตัดสินเจ้าของ 11 ธ.ค. 2569: รุ่นแรกใช้ค่าเดียว 7 วัน (min = max = 7 ค่าที่สั้นสุดในช่วง จึงไม่ปล่อยช่องว่างให้กลุ่ม 4) "
           "แม้เอกสารให้ 7-14 วันตามกลุ่มสาร การแยกระยะตามกลุ่มเลื่อนไปรุ่น 2; "
           "ไม่มีแหล่งให้จำนวนครั้ง; เพลี้ยจักจั่นมะม่วง (หน้า 104) เขียนเพียง \"พ่นซ้ำตามความจำเป็น\""),
    "ไรแดง": ("5", "10", "2", "พ่นทั่วหน้าใบแก่ ถ้ายังพบพ่นซ้ำห่าง 5-10 วัน",
        "doa_insect_2562;doa_safe_2566;pest_situation_2568_11",
        "safe2566 PDF หน้า 109 บรรทัด 12089-12105 และ 12106-12234 (มะละกอ); หน้า 122 บรรทัด 13833-13870 (ส้ม); "
        "หน้า 236 บรรทัด 26098-26102; insect2562 PDF หน้า 53 บรรทัด 1603-1613; safe2566 หน้า 95 (ทุเรียน); "
        "pest_situation_2568_11 PDF หน้า 16 บรรทัด 664-666 (ไรแดงแอฟริกันทุเรียน)",
        C, "คำตัดสินเจ้าของ Q36 11 ธ.ค. 2569: min 5 max 10 แอปใช้ min (5 วัน ค่าปลอดภัยกว่า); แหล่งข้อมูลขัดแย้งกัน: "
           "รายงานสถานการณ์ศัตรูพืชระบาด ณ 12 พ.ย. 2568 (ระบุทุเรียนโดยตรง แต่ไม่ระบุผู้จัดทำในไฟล์) ให้โพรพาร์ไกต์ 30% WP หรืออะมิทราซ 20% EC "
           "พ่นทุก 7-10 วัน; ค่า 5 วันมาจากพืชอื่นดังนี้; ตารางทุเรียนเขียน \"พ่นซ้ำตามความจำเป็น\" ไม่มีตัวเลข ค่ามาจากไรชนิดเดียวกัน (Eutetranychus africanus) ในพืชอื่น: "
           "มะละกอ พ่น 2 ครั้ง ห่างกัน 5 วัน; ส้ม ถ้ายังพบให้พ่นซ้ำอีก 1 ครั้ง ห่างจากครั้งแรก 5 วัน; สองพืชตรงกัน; "
           "ระยะที่สารได้ผลในมะละกอ: เฮกซีไทอะซอกซ์ (10A) 21 วัน อะมิทราซ (19) 10 วัน; โพรพาร์ไกต์ (12C) บนทุเรียนได้ผล 28 วัน (chomchaj1999_ppc ดู active_ingredients.csv) "
           "สารที่ได้ผลนานกว่าชั่วอายุ 14 วัน ใช้ 1 ครั้งต่อรอบหมุนเวียน (หน้า 236) จึงไม่ควรพ่นเฮกซีไทอะซอกซ์หรือโพรพาร์ไกต์ซ้ำในอีก 5-10 วัน "
           "ให้พ่นครั้งที่ 2 ด้วยกลุ่มอื่น [อนุมาน]; ตารางส้มให้ใช้เฮกซีไทอะซอกซ์เพียง 1-2 ครั้งต่อปีเพราะไรดื้อได้; "
           "จำนวน 2 ครั้งเป็นต่อการพบระบาด ไม่ใช่ต่อรุ่น"),
    "phytophthora_root_foot_rot": ("7", "20", "", "ทาแผลซ้ำจนแผลแห้ง (ทาแผล ไม่ใช่พ่น)",
        "doa_disease_2562",
        "disease2562 PDF หน้า 13 บรรทัด 343-345; หน้า 21 บรรทัด 523-527; หน้า 22 บรรทัด 543",
        C, "ฉบับเดียวกันให้สองค่า: หน้า 13 ทาแผลด้วยฟอสอีทิล-อะลูมิเนียมหรือเมทาแลกซิลทุก 7 วันจนแผลแห้ง; "
           "หน้า 21 ทาแล้วตรวจแผลหลัง 15-20 วัน ถ้ายังฉ่ำน้ำให้ทาซ้ำอีก 3-4 ครั้ง; "
           "การฉีดกรดฟอสโฟนัสเข้าลำต้นต้นโทรมทิ้งใบเกิน 50% ฉีดทุก 1-2 เดือนจนฟื้น (หน้า 22) เป็นวิธีต่างหาก ไม่ได้รวมในตัวเลข; "
           "ต้นฉบับเตือนว่าการพ่นหรือราดดินป้องกันทุก 6 เดือนหรือ 1 ปีในต้นปกติสิ้นเปลืองและเสี่ยงดื้อยา (หน้า 22)"),
    "phytophthora_fruit_rot": ("7", "10", "1-2", "พ่นทั่วทรงพุ่มเมื่อพบผลเน่า",
        "doa_disease_2562", "disease2562 PDF หน้า 18 บรรทัด 408-411; หน้า 22 บรรทัด 566-569",
        V, "เมทาแลกซิลหรือฟอสอีทิล-อะลูมิเนียม พ่นทั่วทรงพุ่ม 1-2 ครั้ง ทุก 7-10 วัน หยุดพ่นก่อนเก็บเกี่ยวอย่างน้อย 15 วัน (หน้า 18); "
           "หน้า 22 ให้พ่นครั้งสุดท้ายก่อนเก็บผลไม่น้อยกว่า 20 วัน (เรื่องวันหยุดพ่น ไม่ใช่ระยะห่าง); "
           "จำนวน 1-2 ครั้งต่อการพบโรคหนึ่งครั้ง"),
    "rhizoctonia_leaf_blight": ("7", "10", "", "พ่นที่ใบทั่วต้นเมื่อพบการระบาด",
        "doa_disease_2562", "disease2562 PDF หน้า 23 บรรทัด 604-609",
        V, "เฮกซะโคนาโซล หรือสารทองแดง พ่นทุก 7-10 วัน; ต้นฉบับไม่ระบุจำนวนครั้ง"),
    "pink_disease": ("", "", "", "พ่นกิ่งและลำต้นหลังตัดหรือถากส่วนเป็นโรค",
        "doa_disease_2562;doa_oard8_2563", "disease2562 PDF หน้า 26 บรรทัด 651-668; oard8 PDF หน้า 59", V,
        NOT_FOUND + "; แปลงที่เคยระบาดรุนแรงให้พ่นป้องกันตามกิ่งช่วงฤดูฝน \"เสมอ\" ไม่มีตัวเลข; "
        "oard8 ให้ใช้เบโนมิลในแหล่งที่ระบาดประจำ ไม่มีระยะห่าง; " + SEARCHED),
    "powdery_mildew": ("7", "7", "", "พ่นเมื่อเริ่มพบการระบาด (กำมะถัน ทุก 7 วัน)",
        "doa_disease_2562;nkpt_ext_mango_2565",
        "nkpt PDF หน้า 2 (ระวังโรคราแป้งในมะม่วง ข้อการป้องกันกำจัด); disease2562 PDF หน้า 29 บรรทัด 739-742", V,
        "เอกสารโรคทุเรียน 2562 ไม่มีระยะห่าง; ค่ามาจากราแป้งมะม่วง (Oidium mangiferae ต่างพืช) ในเอกสารเตือนภัยจังหวัดนครปฐม "
        "ที่เรียบเรียงจากกรมวิชาการเกษตร: ซัลเฟอร์ 80% WG หรือ WP 20 กรัมต่อน้ำ 20 ลิตร ทุก 7 วัน; คำว่า \"ทุก 7 วัน\" "
        "พิมพ์ต่อท้ายบรรทัดซัลเฟอร์ [อนุมาน] ใช้กับกำมะถัน (FRAC M 02) เท่านั้น ไม่ใช้กับคาร์เบนดาซิม/เบโนมิล (กลุ่ม 1) "
        "ซึ่งยังไม่มีระยะห่าง; ต้นฉบับเตือนไม่พ่นกำมะถันตอนอากาศร้อนหรือแดดจัดเพราะพืชไหม้; ไม่ระบุจำนวนครั้ง"),
    "anthracnose": ("7", "10", "1-2", "แหล่งที่ระบาดประจำ พ่นระยะแตกใบอ่อน",
        "doa_disease_2562", "disease2562 PDF หน้า 32 บรรทัด 785-795",
        V, "พ่นทั่วต้น ทุก 7-10 วัน จำนวน 1-2 ครั้ง ช่วงแตกใบอ่อนในแหล่งที่ระบาดประจำ; "
           "ถ้ายังระบาดหลังตัดส่วนเป็นโรค พ่นทุก 7-10 วัน หรือตามฉลาก"),
    "phomopsis_leaf_spot": ("", "", "", "ตัดใบที่เป็นโรคออก ไม่ระบุช่วงพ่น",
        "doa_disease_2562", "disease2562 PDF หน้า 33 บรรทัด 825-829", V,
        NOT_FOUND + "; ส่วนการป้องกันกำจัดของเอกสารนี้ไม่มีสารเคมี; " + SEARCHED),
    "algal_leaf_spot": ("", "", "", "พ่นทั่วต้นหลังตัดแต่งกิ่งหลังเก็บเกี่ยว",
        "doa_disease_2562;doa_oard8_2563", "disease2562 PDF หน้า 35 บรรทัด 862-869; หน้า 36; oard8 PDF หน้า 57", V,
        NOT_FOUND + "; " + SEARCHED),
    "sooty_mold": ("", "", "", "ควบคุมแมลงปากดูดที่ขับสารเหนียว",
        "doa_disease_2562;doa_oard8_2563", "disease2562 PDF หน้า 37 บรรทัด 906-918; หน้า 38; oard8 PDF หน้า 61", V,
        NOT_FOUND + "; ราดำหายเมื่อคุมเพลี้ยได้ ระยะห่างของการพ่นให้ตามแมลงต้นเหตุ (เพลี้ยแป้ง เพลี้ยหอย) [อนุมาน]; " + SEARCHED),
    "fusarium_dieback": ("", "", "", "พ่นกิ่งและลำต้นเมื่อพบราคลุมกิ่งมาก",
        "doa_disease_2562", "disease2562 PDF หน้า 27 บรรทัด 695-698", V, NOT_FOUND + "; " + SEARCHED),
}

# Short reasons used in reason_th. Each one rests on a column already in the data set (source given).
R_START_INSECT = "กรมวิชาการเกษตรแนะนำกลุ่มนี้สำหรับศัตรูพืชชนิดนี้"
R_NEXT = "กลไกการออกฤทธิ์ต่างจากขั้นก่อน ใช้สลับเพื่อชะลอการดื้อยา"
R_BEE = "พิษสูงต่อผึ้ง ห้ามพ่นช่วงดอกบาน"            # active_ingredients.bee_toxicity = high
R_UNM = "ออกฤทธิ์ทางกายภาพ ไม่จำเพาะตำแหน่ง"           # IRAC UNM group name
R_ONCE = "ใช้ได้ 1 ครั้งต่อรุ่นของไร"                  # active_ingredients.once_per_generation = 1
R_FRAC = {  # FRAC Code List 2026 resistance risk, as in moa_groups.csv
    "low": "เสี่ยงดื้อยาต่ำ ใช้คั่นระหว่างกลุ่มที่เสี่ยงสูง",
    "medium": "เสี่ยงดื้อยาปานกลาง",
    "medhigh": "เสี่ยงดื้อยาปานกลางถึงสูง ไม่ควรใช้ติดกัน",
    "high": "เสี่ยงดื้อยาสูง ไม่ควรใช้ติดกัน",
    "bio": "จุลินทรีย์ ยังไม่พบรายงานการดื้อ",
}
FRAC_RISK = {"1": "high", "3": "medium", "4": "high", "7": "medhigh", "11": "high",
             "P 07": "low", "M 01": "low", "M 02": "low", "M 03": "low", "BM 02": "bio"}

# target -> (ordered groups, why this order). Author's judgement, see module docstring.
ORDER_PEST = {
    "หนอนเจาะเมล็ด": (["3", "1"], "สองกลุ่มสลับกันไปมา ลำดับเริ่มต้นเลือกเอง"),
    "เพลี้ยไก่แจ้": (["4", "3", "1"], "ลำดับเลือกเอง ทุกกลุ่มพิษสูงต่อผึ้งเท่ากันตามข้อมูลสาร จึงไม่มีกลุ่มใดเหมาะช่วงดอกกว่ากัน"),
    "หนอนเจาะผล": (["3"], ""),
    "เพลี้ยแป้ง": (["UNM", "1"], "เริ่มด้วยน้ำมันปิโตรเลียมเพราะออกฤทธิ์ทางกายภาพ (IRAC UNM) " + INF + " ว่าแรงกดดันการดื้อต่ำกว่า"),
    "เพลี้ยไฟ": (["4", "2"], "สองกลุ่มสลับกันไปมา ลำดับเริ่มต้นเลือกเอง ทั้งสองกลุ่มพิษสูงต่อผึ้ง"),
    "ด้วงหนวดยาวเจาะลำต้น": (["4"], ""),
    "เพลี้ยหอย": (["UNM", "4"], "เริ่มด้วยน้ำมันปิโตรเลียมเพราะออกฤทธิ์ทางกายภาพ (IRAC UNM) และพิษต่อผึ้งต่ำ (bee_toxicity = low) ส่วนไดโนทีฟูแรนพิษสูงต่อผึ้ง " + INF),
    "เพลี้ยจักจั่น": (["9", "16", "29", "4"], "แยกกลุ่ม 9 กับ 29 ไม่ให้ติดกัน เพราะทั้งคู่ออกฤทธิ์ที่อวัยวะคอร์โดโทนัล (ต่างตำแหน่งกันตาม IRAC) " + INF +
                     "; ไว้กลุ่ม 4 ท้ายสุดเพราะพิษสูงต่อผึ้งตามข้อมูลสาร กลุ่ม 9 16 29 พิษต่อผึ้งต่ำ (bee_toxicity = low ใน active_ingredients.csv)"),
    "ไรแดง": (["12", "10", "19"], "ลำดับเลือกเอง โพรพาร์ไกต์ (กลุ่ม 12) และเฮกซีไทอะซอกซ์ (กลุ่ม 10) ใช้ได้ 1 ครั้งต่อรุ่นตาม once_per_generation"),
}
ORDER_DISEASE = {
    "phytophthora_root_foot_rot": (["P 07", "4", "M 01"],
        "สลับฟอสเอทิลอะลูมิเนียมกับเมทาแลกซิลตรงกับที่ สวพ.6 (2565) อ้างคำแนะนำปี 2560 ว่า พ่นทุก 7 วันสลับกับเมทาแลกซิล (ดู recommendations.csv) "
        "แต่ไม่ได้ตรวจต้นฉบับปี 2560; เมทาแลกซิลใช้เมื่อพบโรคตามกรมวิชาการเกษตร (2562) และไม่เกิน 2 ครั้งต่อปีตาม disease_rules.csv; "
        "ไม่ใส่เห็ดเรืองแสงเพราะไม่มีรหัส FRAC; จุลินทรีย์ FRAC BM 02 อยู่แถว role = supplementary ไม่อยู่ในลำดับ"),
    "phytophthora_fruit_rot": (["P 07", "4"], "ลำดับเลือกเอง เริ่มด้วยกลุ่มเสี่ยงดื้อต่ำ"),
    "rhizoctonia_leaf_blight": (["7", "M 01", "3", "M 03", "1"], "คั่นกลุ่มเสี่ยงดื้อสูงหรือปานกลางด้วยกลุ่ม M " + INF),
    "pink_disease": (["3", "M 01", "1"], "คั่นด้วยกลุ่ม M " + INF),
    "powdery_mildew": (["M 02", "1"], "ลำดับเลือกเอง เริ่มด้วยกลุ่มเสี่ยงดื้อต่ำ"),
    "anthracnose": (["3", "M 03", "11", "M 01", "1"], "คั่นกลุ่มเสี่ยงดื้อสูงหรือปานกลางด้วยกลุ่ม M " + INF),
    "phomopsis_leaf_spot": (["1"], ""),
    "algal_leaf_spot": (["M 01"], ""),
    "sooty_mold": (["M 01"], ""),
    "fusarium_dieback": (["3", "M 01", "11", "1"], "คั่นด้วยกลุ่ม M " + INF + "; คาร์เบนดาซิมและไพราโคลสโตรบินมาจากงานวิจัย ไม่ใช่คำแนะนำทางการ (ดู recommendation_type)"),
}


def read(name):
    return list(csv.DictReader(io.open(os.path.join(OUT, name), encoding="utf-8-sig")))


def main():
    pests = read("pests.csv")
    ais = {a["id"]: a for a in read("active_ingredients.csv")}
    recs = read("recommendations.csv")
    srcs = {s["id"] for s in read("sources.csv")}
    rules = read("disease_rules.csv")
    max_consec = {(d["disease_id"], d["frac_group"]): d["max_consecutive_same_group"] for d in rules}

    targets = []  # (target_type, target_id, [pest_ids], order, order_note)
    groups = {}
    for p in pests:
        if p["type"] in ("แมลง", "ไร"):
            groups.setdefault(p["visual_group"], []).append(p["id"])
    no_rec = []
    for vg, pids in groups.items():
        if not any(r["pest_id"] in pids for r in recs):
            no_rec.append(("pest_group", vg))
            continue
        targets.append(("pest_group", vg, pids) + ORDER_PEST[vg])
    for p in pests:
        if p["type"] == "โรค":
            if not any(r["pest_id"] == p["id"] for r in recs):
                no_rec.append(("disease", p["id"]))
                continue
            targets.append(("disease", p["id"], [p["id"]]) + ORDER_DISEASE[p["id"]])
    assert set(ORDER_PEST) == {t[1] for t in targets if t[0] == "pest_group"}
    assert set(ORDER_DISEASE) == {t[1] for t in targets if t[0] == "disease"}

    rows = []
    for ttype, tid, pids, order, order_note in targets:
        trecs = [r for r in recs if r["pest_id"] in pids]
        by_group, mixes, skipped, rec_pests = {}, [], [], sorted({r["pest_id"] for r in trecs})
        for r in trecs:
            aid = r["active_ingredient_id"]
            if "+" in aid:
                parts = aid.split("+")
                mixes.append((aid, ais[parts[0]]["moa_system"], [ais[x]["moa_group_code"] for x in parts]))
                continue
            a = ais[aid]
            assert a["thai_status"] == "ใช้ได้" or not a["moa_group_code"], (aid, a["thai_status"])
            if not a["moa_group_code"]:
                skipped.append(aid)
                continue
            by_group.setdefault(a["moa_group_code"], []).append(r)
        supp = sorted(g for g in by_group if g in SUPPLEMENTARY) if ttype == "disease" else []
        assert set(by_group) - set(supp) == set(order), (tid, sorted(by_group), order)
        assert all(order[i] != order[i + 1] for i in range(len(order) - 1)), tid
        single = len(order) == 1
        others = [p for p in pids if p not in rec_pests]
        common = []
        if others:
            common.append("ชนิดอื่นในกลุ่มภาพนี้ (" + ", ".join(others) + ") ไม่มีคำแนะนำสารของตัวเอง "
                          + INF + " แอปใช้ลำดับเดียวกันตามคำตัดสินให้วางแผนระดับ visual_group และขึ้นป้าย "
                          "\"อ้างอิงจากชนิดใกล้เคียง\" สำหรับชนิดที่ไม่อยู่ใน basis_pest_ids")
        if skipped:
            common.append("ไม่ใส่ " + ", ".join(skipped) + " เพราะไม่มีรหัสกลุ่มกลไกการออกฤทธิ์")
        if ttype == "pest_group" and len(order) == 2:
            common.append("มี 2 กลุ่ม แผน 3 รุ่นให้วนกลับขั้น 1 ในรุ่นที่ 3")

        def mix_notes(g):
            out = []
            for aid, system, codes in mixes:
                if g not in codes:
                    continue
                missing = [c for c in codes if c not in order]
                out.append("สูตรผสม %s (%s %s) เป็นผลิตภัณฑ์เดียว ไม่ใช่ขั้นแยก ถ้าใช้ ให้นับเป็นการใช้ทุกกลุ่มในสูตร (%s)"
                           % (aid, system, "+".join(codes), ", ".join(codes))
                           + (" กลุ่ม " + ", ".join(missing) + " ไม่มีขั้นของตัวเองในลำดับนี้ แต่ต้องนับด้วย" if missing else ""))
            return out

        # supplementary: one row per active ingredient (each has its own way of use; ";" keeps meaning "pick one")
        steps = [(str(i), g, "rotation", by_group[g]) for i, g in enumerate(order, 1)]
        for g in supp:
            for aid in sorted({r["active_ingredient_id"] for r in by_group[g]}):
                steps.append(("", g, "supplementary", [r for r in by_group[g] if r["active_ingredient_id"] == aid]))
        for step, g, role, gr in steps:
            i = int(step) if step else 0
            aids = sorted({r["active_ingredient_id"] for r in gr})
            basis = sorted({r["pest_id"] for r in gr})
            inferred = "1" if any(p not in basis for p in pids) else "0"
            src = set()
            for r in gr:
                src.update(r["source_ids"].split(";"))
            src.add(FRAC if ttype == "disease" else IRAC)
            reason, bee_note = [], ""
            if role == "supplementary":
                reason += [R_FRAC[FRAC_RISK[g]], R_SUPP]
            elif ttype == "disease":
                reason.append("เสี่ยงดื้อยาต่ำ" if single and FRAC_RISK[g] == "low" else R_FRAC[FRAC_RISK[g]])
                if i > 1 and FRAC_RISK[g] in ("high", "medhigh", "medium"):
                    reason.append("กลไกต่างจากขั้นก่อน")
            else:
                if g == "UNM":
                    reason.append(R_UNM)
                reason.append(R_START_INSECT if i == 1 else R_NEXT)
                if any(ais[a]["once_per_generation"] == "1" for a in aids):
                    reason.append(R_ONCE)
                if any(ais[a]["bee_toxicity"] == "high" for a in aids):
                    reason.append(R_BEE)
                    unv = [a for a in aids if ais[a]["bee_toxicity"] == "high" and ais[a]["bee_verified"] != "1"]
                    bee_note = ("พิษต่อผึ้งมาจาก active_ingredients.csv (bee_toxicity)" +
                                (" ยังไม่ได้ยืนยันสำหรับ " + ", ".join(unv) + " (bee_verified = 0)" if unv else " ยืนยันแล้ว (bee_verified = 1)"))
            notes = []
            if role == "supplementary":
                notes.append("คำตัดสินเจ้าของ 11 ธ.ค. 2569: จุลินทรีย์ใช้เสริมได้ต่อเนื่อง ไม่อยู่ในลำดับ step และไม่นับในการสลับกลุ่ม")
                notes.append("วิธีใช้ตามกรมวิชาการเกษตร (2562): " + " ; ".join(
                    r["timing_or_threshold"] for r in gr if r["timing_or_threshold"]))
                status = C if any(r["verification_status"] == C for r in gr) else V
            elif single:
                notes.append(ONE_GROUP)
                if g.startswith("M "):
                    notes.append("กลุ่ม M เสี่ยงดื้อยาต่ำตาม FRAC 2026 และ disease_rules.csv ไม่กำหนดเพดานครั้งติดกัน แต่ยังต้องดูฉลากและ PHI")
                status = C if any(r["verification_status"] == C for r in gr) else V
            else:
                notes.append("ลำดับเป็นการตัดสินของผู้เชี่ยวชาญ ไม่มีแหล่งกำหนดลำดับสำหรับทุเรียน: " + order_note
                             if order_note else "ลำดับเป็นการตัดสินของผู้เชี่ยวชาญ ไม่มีแหล่งกำหนดลำดับสำหรับทุเรียน")
                notes.append("กลุ่มที่ใช้ได้และรหัสกลุ่มมาจาก recommendations.csv และ active_ingredients.csv ซึ่งตรวจแหล่งแล้ว")
                if any(r["verification_status"] == C for r in gr):
                    notes.append("คำแนะนำของบางสารในขั้นนี้มีแหล่งข้อมูลขัดแย้งกัน (ดู recommendations.csv)")
                status = M
            if ttype == "disease" and role == "rotation":
                mc = max_consec.get((tid, g), "")
                if mc:
                    notes.append("ใช้ติดกันไม่เกิน %s ครั้ง (disease_rules.csv)" % mc)
            if bee_note:
                notes.append(bee_note)
            if len(aids) > 1:
                notes.append("สารคั่นด้วย ; ให้เลือกใช้ตัวใดตัวหนึ่ง นับเป็นกลุ่มเดียวกัน")
            notes += mix_notes(g)
            src = sorted(s for s in src if s)
            assert all(s in srcs for s in src), (tid, src)
            assert all("+" not in a for a in aids)
            rows.append([ttype, tid, step, role, g, ";".join(aids), ";".join(basis), inferred,
                         " ".join(reason), ";".join(src), status, " | ".join(notes + common)])
        # every mixture must be noted on at least one row of its target
        for aid, system, codes in mixes:
            assert any(c in order for c in codes), (tid, aid)

    write(os.path.join(OUT, "rotation_sequences.csv"), COLS, rows, 9, 10)
    print("rotation_sequences.csv", len(rows), "rows,", len(targets), "targets; no recommendation:",
          ", ".join("%s:%s" % x for x in no_rec))

    # ---- spray_intervals.csv: one row per target of rotation_sequences.csv ----
    assert set(INTERVAL) == {t[1] for t in targets}, set(INTERVAL) ^ {t[1] for t in targets}
    win = {}  # pest_id -> rotation window W (days) used by the app
    for r in read("pest_life_cycle.csv"):
        if r["stage"] == "generation" and r["is_app_value"] == "1" and r["rotation_window_days"]:
            assert r["pest_id"] not in win, r["pest_id"]
            win[r["pest_id"]] = (int(r["rotation_window_days"]), r["is_estimate"] == "1")
    si = []
    entries = []
    for t in targets:
        tid = t[1]
        rows_t = [(APPLIES_TO.get(tid, []), INTERVAL[tid])] + EXTRA_ROWS.get(tid, [])
        if len(rows_t) > 1:  # every row limited, lists disjoint
            flat = [a for ap, _ in rows_t for a in ap]
            assert all(ap for ap, _ in rows_t) and len(flat) == len(set(flat)), tid
        for ap, val in rows_t:
            entries.append((t, ap, val, sorted({a for ap2, _ in rows_t if ap2 is not ap for a in ap2})))
    assert set(EXTRA_ROWS) <= set(INTERVAL) and set(HINT) <= set(INTERVAL) and set(V2_BY_GROUP) <= set(INTERVAL)
    for (ttype, tid, pids, order, order_note), applies, val, sibling in entries:
        mn, mx, n, note, sid, loc, status, notes = val
        basis = sorted({r["pest_id"] for r in recs if r["pest_id"] in pids})
        inferred = "1" if any(p not in basis for p in pids) else "0"
        assert (mn == "") == (mx == "") and (not mn or int(mn) <= int(mx)), tid
        assert len(note) <= 60, (tid, len(note))
        lc, extra = "", []
        if ttype == "pest_group":
            ws = [win[p] for p in pids if p in win]
            assert ws, tid
            w = max(x[0] for x in ws)
            lc = str(-(-w // 3))  # ceil(W / 3)
            extra.append(LC_RULE % w)
            est = [p for p in pids if p in win and win[p][1] and win[p][0] == w]
            if est:
                extra.append("W ของ " + ", ".join(est) + " เป็นค่าประมาณ (is_estimate = 1) ค่าที่คำนวณได้จึงเป็นค่าประมาณด้วย")
            if mn and int(mn) < int(lc):
                extra.append("ระยะจากแหล่ง %s วัน สั้นกว่าค่าจากวงจรชีวิต %s วัน: พ่นกลุ่มเดียวกันห่าง %s วันได้ไม่เกิน 3 ครั้งใน %d วัน "
                             "แล้วต้องเปลี่ยนกลุ่ม" % (mn, lc, mn, w))
            if S66 not in sid.split(";"):
                sid = sid + ";" + S66
            loc = loc + "; " + S66P
        basis_kind = "source" if mn else ("lifecycle_formula" if lc else "user_setting")
        if applies:
            assert mn, tid
            t_ais = {r["active_ingredient_id"] for r in recs if r["pest_id"] in pids}
            assert all(a in ais and a in t_ais for a in applies), (tid, applies)
            rest = sorted(t_ais - set(applies) - set(sibling))
            extra.append("ระยะ %s-%s วันใช้กับ %s เท่านั้น (applies_to_active_ingredient_ids)" % (mn, mx, ", ".join(applies))
                         + (" สารอื่นของเป้าหมายนี้ที่มีแถวของตัวเอง: " + ", ".join(sibling) if sibling else "")
                         + (" สารอื่นของเป้าหมายนี้ (%s) ยังไม่มีระยะจากแหล่ง ให้ใช้ตามฉลากหรือผู้ใช้ตั้ง" % ", ".join(rest) if rest else ""))
        hint, hint_src = HINT.get(tid, ("", "")) if not applies or applies == APPLIES_TO.get(tid, []) else ("", "")
        if hint:
            assert basis_kind == "user_setting" and not mn and not mx, tid
            assert all(x in srcs for x in hint_src.split(";")), (tid, hint_src)
            extra.append(HINT_NOTE[tid])
        v2 = V2_BY_GROUP.get(tid, "")
        if v2:
            extra.append(V2_NOTE)
        assert all(x in srcs for x in sid.split(";")), (tid, sid)
        si.append([ttype, tid, ";".join(basis), inferred, mn, mx, lc, basis_kind, ";".join(applies), n, note, sid, loc, status,
                   " | ".join([notes] + extra), hint, hint_src, v2])
    keys = [(r[0], r[1], r[8]) for r in si]
    assert len(keys) == len(set(keys)), "duplicate (target_type, target_id, applies_to) key"
    write(os.path.join(OUT, "spray_intervals.csv"), SI_COLS, si, 11, 13)
    print("spray_intervals.csv", len(si), "rows;", sum(1 for r in si if r[4]), "with interval from source,",
          sum(1 for r in si if r[8]), "limited to listed substances,",
          sum(1 for r in si if r[6]), "with lifecycle value,", sum(1 for r in si if r[7] == "user_setting"), "user_setting")


def write(path, cols, rows, i_src, i_status):
    with io.open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, lineterminator="\r\n")
        w.writerow(cols)
        for row in rows:
            assert len(row) == len(cols) and row[i_src] and row[i_status] in (V, C, M), row
            w.writerow(row)


if __name__ == "__main__":
    main()
