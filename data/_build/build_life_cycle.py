# -*- coding: utf-8 -*-
"""Build data/pest_life_cycle.csv (durian-expert, 2026-12-09).

Usage (from the project folder):  python data/_build/build_life_cycle.py data

Every number comes from a source that was opened and read on 2026-12-09.
source_location gives the PDF page (as counted by the PDF reader, not the printed page number)
and the line in the text files under data/_build/source_text/ (insect2562.txt, safe2566.txt),
or the line in a text extraction of the PDF that is not kept in the project (doa_fruit_insects_2557,
doa_oard8_2563). Text marked [อนุมาน] is the author's inference, not from the source.
"""
import csv, io, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "data"

V = "ยืนยันจากแหล่งที่เปิดอ่าน"
C = "แหล่งข้อมูลขัดแย้งกัน"
M = "จากความจำ ยังไม่ได้ยืนยัน"
INF = "[อนุมาน]"

I62 = "doa_insect_2562"
S66 = "doa_safe_2566"
A57 = "doa_fruit_insects_2557"
O8 = "doa_oard8_2563"
PSY = "pertanika_psyllid_1987"
PMI = "francis_pminor_2012"

DUR = "บนทุเรียน"
MONTH = INF + " ต้นฉบับเขียนเป็นเดือน แปลงเป็นวันโดยคิดเดือนละ 30 วัน"
S66_THRIPS = ("กรมวิชาการเกษตร (2566) กำหนดวงจรชีวิตเพลี้ยไฟโดยเฉลี่ย 14 วัน (ช่วง 12-20 วัน ขึ้นกับอุณหภูมิ) "
              "เพื่อใช้กำหนดรอบหมุนเวียนสาร ใน 1 ชั่วอายุขัยใช้สารกลุ่มเดียวกันไม่เกิน 3 ครั้ง")
S66_LOC_THRIPS = "PDF หน้า 234 บรรทัด 25992-25994 (safe2566.txt)"
S66_LOC_MITE = "PDF หน้า 236 บรรทัด 26098 (safe2566.txt)"
S66_LOC_CAT = "PDF หน้า 234 บรรทัด 25994-25995 (safe2566.txt)"

COLS = ["pest_id", "stage", "days_min", "days_max", "days_typical", "host_or_condition", "generations_per_year",
        "source_ids", "source_location", "verification_status", "notes",
        "rotation_window_days", "is_app_value", "is_estimate", "days_from_gen_start",
        "stage_desc_th", "stage_desc_source"]

# Short text for the stage slider in the app (owner request 11 Dec 2569): what can be seen and where,
# at most 60 characters, taken only from the DOA document doa_insect_2562 (insect2562.txt).
# Empty when the DOA text does not describe the stage (the row's own numbers may come from other sources,
# so stage_desc_source names the source of the text, which can differ from source_ids).
D = I62 + " PDF หน้า %s บรรทัด %s (insect2562.txt)"
STAGE_DESC = {
    ("durian_seed_borer", "egg"): ("ไข่ฟองเดี่ยว วางบนผลทุเรียนขณะผลยังอ่อน", D % ("18", "578-579")),
    ("durian_seed_borer", "nymph_or_larva"): ("หนอนอยู่ในผล กัดกินเมล็ด รอยเจาะเล็กมาก สังเกตยาก", D % ("18", "579-582")),
    ("durian_seed_borer", "pupa"): ("หนอนเจาะรูกลมออกจากผล แล้วเข้าดักแด้ในดิน", D % ("18", "586-587")),
    ("durian_seed_borer", "adult"): ("ผีเสื้อกลางคืน วางไข่บนผลอ่อน พบได้ที่กับดักแสงไฟ", D % ("18", "578, 589-590")),
    ("durian_psyllid", "egg"): ("ตุ่มสีเหลืองหรือน้ำตาล เป็นกลุ่มในเนื้อใบ", D % ("24", "725")),
    ("durian_psyllid", "nymph_or_larva"): ("ตัวอ่อนบนใบอ่อน มีปุยขาวยาวที่ท้ายตัวคล้ายหางไก่", D % ("24", "726-728, 731")),
    ("durian_psyllid", "adult"): ("สีน้ำตาลปนเขียว ยาวราว 5 มม. ไม่ค่อยบินถ้าไม่ถูกรบกวน", D % ("24", "729-730")),
    ("yellow_peach_moth", "egg"): ("ไข่วางบนเปลือกผลทุเรียน", D % ("28", "840")),
    ("yellow_peach_moth", "nymph_or_larva"): ("หนอนหัวสีน้ำตาล แทะผิวแล้วเจาะเข้าเปลือกผล", D % ("28", "840-841")),
    ("yellow_peach_moth", "pupa"): ("ดักแด้ระหว่างหนามผล มีใยและมูลหนอนหุ้มตัว", D % ("28", "843-844")),
    ("yellow_peach_moth", "adult"): ("ผีเสื้อกลางคืนตัวเล็ก ปีกสีเหลือง มีจุดสีดำทั่วปีก", D % ("28", "839-840")),
    ("mealybugs", "egg"): ("ไข่เป็นกลุ่ม ฟักอยู่ในถุงใต้ท้องเพศเมีย", D % ("33", "957-958")),
    ("mealybugs", "nymph_or_larva"): ("ตัวอ่อนสีเหลืองอ่อน ไม่มีผงขาว คลานออกหาที่อยู่", D % ("33", "959-960")),
    ("mealybugs", "adult"): ("เพศเมียอ้วนสั้น สีเหลืองอ่อนหรือชมพู มีผงขาวคล้ายแป้งคลุม", D % ("33", "956-957")),
    ("chili_thrips", "egg"): ("ไข่สีขาวคล้ายเมล็ดถั่ว ฝังในเนื้อใบใกล้เส้นกลางใบ", D % ("36", "1068-1069")),
    ("chili_thrips", "nymph_or_larva"): ("ตัวอ่อนสีเหลืองอ่อนถึงเหลืองส้ม ตัวเล็กมาก", D % ("36", "1069-1071")),
    ("chili_thrips", "pupa"): ("มีตุ่มปีกสั้นที่อก หนวดชี้ไปด้านหน้า", D % ("36", "1072-1073")),
    ("chili_thrips", "adult"): ("ตัวสีเหลืองหรือน้ำตาลอ่อน ขอบปีกมีขนเป็นแผง เคลื่อนไหวเร็ว", D % ("36", "1065-1066")),
    ("durian_longhorn_borer", "egg"): ("ไข่สีขาวขุ่นคล้ายเมล็ดข้าวสาร ฝังในรอยแผลที่เปลือกต้น", D % ("44", "1318, 1322")),
    ("durian_longhorn_borer", "nymph_or_larva"): ("หนอนตัวขาวขุ่น เขี้ยวใหญ่ ไชกินอยู่ใต้เปลือกไม้", D % ("44", "1323-1325")),
    ("durian_longhorn_borer", "pupa"): ("ดักแด้ในช่องกลางกิ่งหรือลำต้น ปิดทางเข้าด้วยขี้ไม้", D % ("45", "1354-1356")),
    ("durian_longhorn_borer", "adult"): ("ด้วงสีน้ำตาล ยาว 5 ซม. ปีกมีจุดเหลืองหรือส้ม หนวดยาว", D % ("43", "1296-1299")),
    ("durian_scale", "adult"): ("เพศผู้มีปีก 1 คู่ แผ่นคลุมตัวเล็กกว่าเพศเมีย", D % ("48", "1448-1449")),
    ("african_red_mite", "adult"): ("เพศเมียอ้วนกลม แบน สีน้ำตาลเข้ม พบด้านบนใบ", D % ("52", "1555-1556, 1575")),
}

OWNER = "เจ้าของตัดสินใจ 9 ธ.ค. 2569"
OWNER_LONG = (OWNER + " ใช้รอบสลับกลุ่มสาร 30 วัน อนุมานจากค่าหนอนผีเสื้อ 30 วันของ doa_safe_2566 ไม่มีแหล่งกำหนดตรง "
              "(แอปต้องบอกลุงว่าเป็นค่าประมาณ)")

def r(pest, stage, dmin, dmax, dtyp, host, gen, srcs, loc, ver, notes="", app="", est=False):
    """app = rotation window (days) the app uses for this pest; set on exactly one row per pest.
    est = True when the app value is an owner-approved estimate with no species data (app must say so).
    The last two columns (stage_desc_th, stage_desc_source) are filled in main() from STAGE_DESC."""
    return [pest, stage, dmin, dmax, dtyp, host, gen, ";".join(srcs), loc, ver, notes,
            app, "1" if app else "", "1" if est else "", "", "", ""]

ROWS = [
    # ------------------------------------------------------------ หนอนเจาะเมล็ด
    r("durian_seed_borer", "egg", "", "", "", "ไข่ฟองเดี่ยวบนผลทุเรียนอ่อน", "", [I62], "PDF หน้า 18 บรรทัด 578-584 (insect2562.txt)", V,
      "ไม่พบแหล่งที่ระบุอายุไข่แยกจากระยะอื่น เอกสารคาดคะเนรวมว่าตั้งแต่ผีเสื้อออกจากดักแด้ ผสมพันธุ์ วางไข่ จนไข่ฟักเป็นหนอน ประมาณ 10 วัน จึงไม่ใส่ตัวเลขในช่องระยะไข่"),
    r("durian_seed_borer", "nymph_or_larva", "30", "40", "38", "ในผลทุเรียน กัดกินเมล็ด", "", [I62, A57, O8],
      "insect2562 PDF หน้า 18 บรรทัด 581-584; แมลงศัตรูไม้ผล 2557 PDF หน้า 7; สวพ.8 PDF หน้า 63", V,
      "ต้นฉบับเขียนว่ากินอยู่ในผลประมาณ 30-40 วัน และคำนวณว่าระยะหนอนประมาณ 38 วัน (48 วันจากผีเสื้อตัวแรกในกับดักถึงหนอนพร้อมเข้าดักแด้ ลบ 10 วัน) เป็นค่าคาดคะเนจากกับดักแสงไฟ ไม่ใช่การเลี้ยงในห้องปฏิบัติการ"),
    r("durian_seed_borer", "pupa", "30", "270", "", "ดักแด้ในดินใต้ต้น", "", [I62, A57, O8],
      "insect2562 PDF หน้า 18 บรรทัด 587-589; แมลงศัตรูไม้ผล 2557 PDF หน้า 7; สวพ.8 PDF หน้า 63", V,
      "ต้นฉบับ: ระยะก่อนเข้าดักแด้ 8-10 วัน (ไม่รวมในช่องตัวเลขนี้) ระยะดักแด้ 1-9 เดือน " + MONTH +
      "; ผีเสื้อที่ออกภายใน 1 เดือนอาจทำลายทุเรียนรุ่นหลังในปีเดียวกัน หรือพักในดินจนฝนต้นปีถัดไปกระตุ้นให้ออก"),
    r("durian_seed_borer", "adult", "7", "10", "", "ผีเสื้อที่จับได้จากกับดักแสงไฟ", "", [I62], "PDF หน้า 18 บรรทัด 589-590 (insect2562.txt)", V, ""),
    r("durian_seed_borer", "generation", "", "", "", DUR, "", [I62, S66], "insect2562 PDF หน้า 18 บรรทัด 582-590; safe2566 " + S66_LOC_CAT, V,
      "ไม่พบแหล่งที่ระบุความยาวรุ่นหรือจำนวนรุ่นต่อปี (ระยะดักแด้ยาว 1-9 เดือน รุ่นจึงยาวและไม่แน่นอน) "
      "| ข้อเสนอเพดานรอบสลับกลุ่มสาร: 30 วัน " + INF + " เหตุผล: ไม่มีแหล่งกำหนดเพดานสำหรับแมลงรุ่นยาวโดยตรง; "
      "ค่ายาวที่สุดที่กรมวิชาการเกษตร (2566) ใช้เป็นตัวอย่างรอบหมุนเวียนคือหนอนผีเสื้อขนาดกลาง เฉลี่ย 30 วัน (ช่วง 25-40 วัน); "
      "การพ่นมุ่งที่ผีเสื้อ ไข่ และหนอนแรกฟักบนผลอ่อนก่อนหนอนเจาะเข้าผล ซึ่งหนอนอยู่ในผลราว 30-40 วัน "
      "ถ้าไม่ตั้งเพดาน กติกา 3 ครั้งต่อรุ่นจะยอมให้ใช้กลุ่มเดิมทั้งฤดู | " + OWNER_LONG, app="30", est=True),
    # ------------------------------------------------------------ เพลี้ยไก่แจ้
    r("durian_psyllid", "egg", "3", "3", "3", "บนใบอ่อนทุเรียน ในเรือนทดลอง 31±7 องศาเซลเซียส ความชื้น 70±30% (มาเลเซีย)", "", [PSY],
      "บทคัดย่อ Pertanika 10(2): 243-246 (AGRIS)", V,
      "งานวิจัยเดียว ทำในมาเลเซีย ใช้ชื่อ Tenaphalara malayensis Crawf. " + INF + " ถือว่าเป็นชนิดเดียวกับ Allocaridara malayensis (Crawford) ที่กรมวิชาการเกษตรใช้ เพราะชื่อชนิดและผู้ตั้งชื่อตรงกัน ยังไม่ได้ตรวจเอกสารอนุกรมวิธาน; "
      "เอกสารกรมวิชาการเกษตรไม่ระบุอายุไข่"),
    r("durian_psyllid", "nymph_or_larva", "16", "16", "16", "บนใบอ่อนทุเรียน ในเรือนทดลอง 31±7 องศาเซลเซียส (มาเลเซีย)", "", [PSY],
      "บทคัดย่อ Pertanika 10(2): 243-246 (AGRIS)", V,
      "ตัวอ่อน 5 วัย อายุวัยละ 3, 3, 3, 3 และ 4 วัน รวม 16 วัน (ผลบวกคำนวณจากตัวเลขในบทคัดย่อ); เอกสารกรมวิชาการเกษตรไม่ระบุอายุตัวอ่อน"),
    r("durian_psyllid", "adult", "9", "180", "", "ทุเรียน", "", [PSY, I62, A57],
      "Pertanika บทคัดย่อ; insect2562 PDF หน้า 24 บรรทัด 730; แมลงศัตรูไม้ผล 2557 PDF หน้า 9", C,
      "ขัดกัน: Gadug และ Mohd Yusof (1987) พบตัวเต็มวัยเพศผู้อายุ 9 วัน เพศเมีย 12 วัน ในเรือนทดลอง; "
      "กรมวิชาการเกษตร (2557, 2562) ระบุว่าตัวเต็มวัยมีอายุยาวถึง 6 เดือน (180 วัน " + MONTH + ") "
      "ความต่างนี้ไม่กระทบรอบหมุนเวียนสาร เพราะใช้ความยาวรุ่น"),
    r("durian_psyllid", "generation", "19", "27", "19", "บนใบอ่อนทุเรียน ในเรือนทดลอง 31±7 องศาเซลเซียส (มาเลเซีย)", "", [PSY],
      "บทคัดย่อ Pertanika 10(2): 243-246 (AGRIS)", V,
      "ไข่ถึงตัวเต็มวัย 19 วัน ระยะก่อนวางไข่ 7 วัน และค่า generation time (T) จากตารางชีวิต 27 วัน; ช่อง days_typical ใช้ 19 วัน (ไข่ถึงตัวเต็มวัย) เพื่อให้รอบสั้นที่สุด " + INF +
      " ไม่พบข้อมูลจากไทย และไม่พบจำนวนรุ่นต่อปี; เพลี้ยไก่แจ้ระบาดเฉพาะช่วงแตกใบอ่อน (กรมวิชาการเกษตร 2562 PDF หน้า 24 บรรทัด 730-731)", app="19"),
    # ------------------------------------------------------------ หนอนเจาะผล Conogethes
    r("yellow_peach_moth", "egg", "4", "4", "4", "ไข่บนเปลือกผลทุเรียน (ประโยคไม่ได้ระบุว่าเลี้ยงบนพืชใด)", "", [I62],
      "insect2562 PDF หน้า 28 บรรทัด 840", V, ""),
    r("yellow_peach_moth", "nymph_or_larva", "12", "13", "", "เลี้ยงด้วยผลละหุ่ง (ไม่ใช่ทุเรียน)", "", [I62, A57],
      "insect2562 PDF หน้า 28 บรรทัด 844; แมลงศัตรูไม้ผล 2557 PDF หน้า 10 บรรทัด 240", V, ""),
    r("yellow_peach_moth", "pupa", "7", "9", "", "เลี้ยงด้วยผลละหุ่ง (ไม่ใช่ทุเรียน)", "", [I62, A57],
      "insect2562 PDF หน้า 28 บรรทัด 844; แมลงศัตรูไม้ผล 2557 PDF หน้า 10 บรรทัด 241", V, ""),
    r("yellow_peach_moth", "adult", "10", "18", "", "เลี้ยงด้วยผลละหุ่ง (ไม่ใช่ทุเรียน)", "", [I62, A57],
      "insect2562 PDF หน้า 28 บรรทัด 844-845; แมลงศัตรูไม้ผล 2557 PDF หน้า 10 บรรทัด 241", V,
      "เพศผู้ 10-18 วัน เพศเมีย 14-18 วัน"),
    r("yellow_peach_moth", "generation", "23", "26", "", "รวมระยะไข่ หนอน ดักแด้ (หนอนและดักแด้เลี้ยงด้วยผลละหุ่ง)", "", [I62, S66],
      "insect2562 PDF หน้า 28 บรรทัด 840-845; safe2566 " + S66_LOC_CAT, V,
      "ไม่พบแหล่งที่ระบุความยาวรุ่นตรง ๆ 23-26 วันเป็นผลบวกระยะไข่ 4 + หนอน 12-13 + ดักแด้ 7-9 วัน " + INF +
      " (ไม่รวมระยะก่อนวางไข่ซึ่งไม่มีข้อมูล); กรมวิชาการเกษตร (2566) ใช้ค่าหนอนผีเสื้อขนาดกลางเฉลี่ย 30 วัน (25-40 วัน) แต่ไม่ได้ระบุชนิดนี้ "
      "แนะนำให้แอปใช้ 23 วัน (ค่าสั้นสุด) ตามหลักใช้รุ่นที่สั้นกว่าเมื่อไม่แน่ใจ", app="23"),
    # ------------------------------------------------------------ เพลี้ยแป้ง
    r("mealybugs", "egg", "6", "10", "", "ไม่ระบุพืชที่เลี้ยง (ไข่ฟักในถุงใต้ท้องเพศเมีย)", "", [I62], "PDF หน้า 33 บรรทัด 958 (insect2562.txt)", V,
      "Francis et al. (2012) พบไข่ P. minor ฟักใน 6.9 วันที่ 25 องศา และ 5.7 วันที่ 29 องศา บนหน่อมันฝรั่งในห้องปฏิบัติการ (Table 1)"),
    r("mealybugs", "nymph_or_larva", "21", "23", "", "Planococcus minor บนหน่อมันฝรั่ง ห้องปฏิบัติการ 25-29 องศาเซลเซียส (ฟลอริดา สหรัฐฯ ไม่ใช่ทุเรียน)", "", [PMI],
      "Florida Entomologist 95(2) หน้า 299-300 และ Table 1", V,
      "ตัวอ่อนเพศเมียรวม 23 วันที่ 25 องศา 21 วันที่ 29 องศา (36 วันที่ 20 องศา) ไม่พบข้อมูลของ P. lilacinus และไม่พบข้อมูลบนทุเรียน"),
    r("mealybugs", "adult", "19.5", "22.2", "", "Planococcus minor เพศเมีย บนหน่อมันฝรั่ง ห้องปฏิบัติการ 25-29 องศาเซลเซียส (ไม่ใช่ทุเรียน)", "", [PMI],
      "Florida Entomologist 95(2) Table 3", V,
      "กรมวิชาการเกษตร (2562) ระบุว่าเพศเมียวางไข่ได้ 600-800 ฟองในเวลา 14 วันแล้วตายไป (PDF หน้า 33 บรรทัด 958)"),
    r("mealybugs", "generation", "26.9", "39.5", "26.9", "Planococcus minor บนหน่อมันฝรั่ง ห้องปฏิบัติการ 25-29 องศาเซลเซียส (ไม่ใช่ทุเรียน)", "2-3", [PMI, I62],
      "Francis et al. 2012 Table 1 และ Table 4; insect2562 PDF หน้า 33 บรรทัด 960-962", C,
      "ขัดกัน: กรมวิชาการเกษตร (2562) ระบุว่าเพลี้ยแป้งขยายพันธุ์ได้ 2-3 รุ่นใน 1 ปี (คิดเป็นรุ่นละราว 4-6 เดือน " + INF + ") "
      "แต่ Francis et al. (2012) พบไข่ถึงตัวเต็มวัยเพศเมีย 26.9 วันที่ 29 องศา 30.8 วันที่ 25 องศา และ generation time 37.7-39.5 วัน; "
      "days_typical ใช้ 26.9 วัน (ค่าสั้นสุด) เพื่อให้รอบหมุนเวียนไม่ยาวเกินจริง " + INF +
      " | " + OWNER + " แอปใช้ประมาณ 27 วัน (ปัดจาก 26.9 วันของ Francis et al. 2012 ซึ่งเลี้ยงบนหน่อมันฝรั่ง ไม่ใช่ทุเรียน) "
      "ไม่ใช้ 2-3 รุ่นต่อปีของกรมวิชาการเกษตร", app="27"),
    # ------------------------------------------------------------ เพลี้ยไฟพริก
    r("chili_thrips", "egg", "6", "9", "", "บนใบอ่อนมังคุด (ไม่ใช่ทุเรียน; ย่อหน้าเดียวกันสรุปว่าเลี้ยงบนใบอ่อนมังคุด)", "", [I62, A57],
      "insect2562 PDF หน้า 36 บรรทัด 1069; แมลงศัตรูไม้ผล 2557 PDF หน้า 27 บรรทัด 658 (บทมังคุด)", V,
      "บนมะม่วง ระยะไข่ 4-7 วัน (แมลงศัตรูไม้ผล 2557 PDF หน้า 54 บรรทัด 1374); บนชมพู่ 3-4 วัน (PDF หน้า 120 บรรทัด 3169)"),
    r("chili_thrips", "nymph_or_larva", "6", "7", "", "บนใบอ่อนมังคุด (ไม่ใช่ทุเรียน)", "", [I62],
      "insect2562 PDF หน้า 36 บรรทัด 1071-1075", V,
      "ตัวอ่อนวัยแรกและวัยที่สองรวมเฉลี่ย 4.3-5.7 วัน ย่อหน้าสรุปว่าระยะตัวอ่อน 6-7 วัน ใช้ค่าสรุป"),
    r("chili_thrips", "pupa", "2.9", "4.1", "", "บนใบอ่อนมังคุด (ไม่ใช่ทุเรียน)", "", [I62],
      "insect2562 PDF หน้า 36 บรรทัด 1074-1075", V, "รวมระยะก่อนเข้าดักแด้และระยะดักแด้"),
    r("chili_thrips", "adult", "22", "22", "22", "บนใบอ่อนมังคุด (ไม่ใช่ทุเรียน)", "", [I62],
      "insect2562 PDF หน้า 36 บรรทัด 1076", V, "บนมะม่วง ตัวเมียอายุประมาณ 15 วัน (แมลงศัตรูไม้ผล 2557 PDF หน้า 54)"),
    r("chili_thrips", "generation", "12", "20", "14", "ค่ากำหนดของกรมวิชาการเกษตรสำหรับเพลี้ยไฟทั่วไป", "", [S66, I62, A57],
      "safe2566 " + S66_LOC_THRIPS, V,
      S66_THRIPS + "; บนมะม่วง ไข่ถึงตัวเต็มวัยประมาณ 15 วัน (แมลงศัตรูไม้ผล 2557 PDF หน้า 54 บรรทัด 1374); "
      "ผลบวกระยะไข่ ตัวอ่อน ดักแด้ บนใบมังคุดจากเอกสารปี 2562 ได้ราว 15-20 วัน " + INF + " ยาวกว่า 14 วัน การใช้ 14 วันจึงไม่ทำให้รอบยาวเกินจริง", app="14"),
    # ------------------------------------------------------------ มอดเจาะลำต้น
    r("shot_hole_borer", "generation", "30", "35", "", "ในลำต้นและกิ่งทุเรียน", "", [I62],
      "PDF หน้า 39 บรรทัด 1181 (insect2562.txt)", V,
      "วงจรชีวิตประมาณ 30-35 วัน พบระบาดตลอดปีในจันทบุรี ระยอง ตราด; เอกสารไม่แยกอายุแต่ละระยะ ไม่ระบุจำนวนรุ่นต่อปี; แอปใช้ 30 วัน (ค่าสั้นสุด) " + INF, app="30"),
    # ------------------------------------------------------------ ด้วงหนวดยาว
    r("durian_longhorn_borer", "egg", "", "14", "", "ไข่ฝังใต้เปลือกต้นทุเรียน", "", [I62, A57, O8],
      "insect2562 PDF หน้า 44 บรรทัด 1323; แมลงศัตรูไม้ผล 2557 PDF หน้า 16; สวพ.8 PDF หน้า 76", V, "ต้นฉบับ: ไข่จะฟักภายใน 14 วัน"),
    r("durian_longhorn_borer", "nymph_or_larva", "90", "384", "", "ใต้เปลือกและในเนื้อไม้ทุเรียน", "", [I62, A57, O8],
      "insect2562 PDF หน้า 44 บรรทัด 1326; แมลงศัตรูไม้ผล 2557 PDF หน้า 16 บรรทัด 426; สวพ.8 PDF หน้า 76 บรรทัด 2640-2641", C,
      "ขัดกัน: เอกสารปี 2562 ระบุระยะหนอนประมาณ 3-6 เดือน (90-180 วัน " + MONTH + ") ส่วนเอกสารปี 2557 และ สวพ.8 ระบุว่าระยะหนอนยาวนานถึง 384 วัน"),
    r("durian_longhorn_borer", "pupa", "", "", "30", "ในกิ่งหรือลำต้นทุเรียน", "", [I62, A57, O8],
      "insect2562 PDF หน้า 45 บรรทัด 1356; แมลงศัตรูไม้ผล 2557 PDF หน้า 16; สวพ.8 PDF หน้า 76", V, "ต้นฉบับ: ระยะดักแด้ประมาณ 1 เดือน " + MONTH),
    r("durian_longhorn_borer", "adult", "120", "180", "", "ทุเรียน", "", [I62],
      "PDF หน้า 43 บรรทัด 1299 (insect2562.txt)", V, "ต้นฉบับ: ตัวเต็มวัยมีอายุขัยประมาณ 4-6 เดือน " + MONTH),
    r("durian_longhorn_borer", "generation", "", "", "", DUR, "", [I62, A57, S66], "ดูแถวระยะอื่นของชนิดนี้; safe2566 " + S66_LOC_CAT, V,
      "ไม่พบแหล่งที่ระบุความยาวรุ่นหรือจำนวนรุ่นต่อปี ผลบวกระยะต่าง ๆ เกิน 4 เดือนถึงมากกว่า 1 ปี " + INF +
      " | ข้อเสนอเพดานรอบสลับกลุ่มสาร: 30 วัน " + INF + " เหตุผลเดียวกับหนอนเจาะเมล็ด (ค่ายาวที่สุดที่กรมวิชาการเกษตร 2566 ใช้เป็นตัวอย่างรอบหมุนเวียน) "
      "ไม่มีแหล่งกำหนดเพดานสำหรับด้วงเจาะลำต้นโดยตรง; คำแนะนำสารของกรมฯ ใช้ฉีดหรือพ่นลำต้นเมื่อพบรอยทำลาย ไม่ได้พ่นเป็นรอบ | " + OWNER_LONG, app="30", est=True),
    # ------------------------------------------------------------ เพลี้ยหอยเกล็ดทุเรียน
    r("durian_scale", "adult", "1", "7", "", "ตัวเต็มวัยเพศผู้ (มีปีก ไม่กินอาหาร) บนทุเรียน", "", [I62],
      "PDF หน้า 48 บรรทัด 1450-1451 (insect2562.txt)", V, "ไม่พบอายุตัวเต็มวัยเพศเมีย ไข่ และตัวอ่อน"),
    r("durian_scale", "generation", "35", "40", "", DUR, "4-5", [I62],
      "PDF หน้า 48 บรรทัด 1450-1451 (insect2562.txt)", V, "วงจรชีวิตประมาณ 35-40 วันต่อรุ่น มีประมาณ 4-5 รุ่นต่อปี; แนะนำให้แอปใช้ 35 วัน (ค่าสั้นสุด) " + INF, app="35"),
    # ------------------------------------------------------------ เพลี้ยจักจั่นฝอย
    r("durian_leafhopper", "generation", "", "", "", "ค่ากำหนดของกรมวิชาการเกษตรสำหรับเพลี้ยไฟทั่วไป ไม่ใช่ข้อมูลของเพลี้ยจักจั่นฝอย", "", [S66],
      "safe2566 " + S66_LOC_THRIPS + " (ค่าของเพลี้ยไฟ)", V,
      "ไม่มีข้อมูลรุ่นของชนิดนี้: เอกสารกรมวิชาการเกษตร 2557, 2562, 2566 และ สวพ.8 ไม่มีชีววิทยาของ Amrasca durianae ค้นเว็บแล้วไม่พบงานวิจัยที่ระบุอายุแต่ละระยะ "
      "(พบแต่ชนิดอื่นในสกุลเดียวกันบนพืชอื่น ซึ่งไม่ได้นำมาใช้) | " + OWNER + " ใช้ 14 วันเป็นค่าประมาณ " + INF +
      " ยืมค่าเพลี้ยไฟ 14 วันของ doa_safe_2566 (" + S66_THRIPS + ") แอปต้องบอกลุงว่าเป็นค่าประมาณ", app="14", est=True),
    # ------------------------------------------------------------ ไรแดงแอฟริกัน
    r("african_red_mite", "egg", "4.5", "4.8", "", "บนใบทุเรียน", "", [I62], "PDF หน้า 52 บรรทัด 1561-1566 (insect2562.txt)", V,
      "เพศเมีย 4.5 วัน เพศผู้ 4.8 วัน"),
    r("african_red_mite", "nymph_or_larva", "4.5", "4.8", "", "บนใบทุเรียน", "", [I62], "PDF หน้า 52 บรรทัด 1563-1568 (insect2562.txt)", V,
      "ตัวอ่อน 3 ระยะ เพศเมีย 1.8 + 1.3 + 1.7 = 4.8 วัน เพศผู้ 1.6 + 1.3 + 1.6 = 4.5 วัน (ผลบวกคำนวณจากตัวเลขในเอกสาร)"),
    r("african_red_mite", "adult", "6.4", "8.0", "", "บนใบทุเรียน", "", [I62], "PDF หน้า 52 บรรทัด 1564-1568 (insect2562.txt)", V,
      "เพศผู้ 6.4 วัน เพศเมีย 8.0 วัน ระยะวางไข่ 4.8 วัน วางไข่เฉลี่ย 14.1 ฟอง"),
    r("african_red_mite", "generation", "", "", "14", "ค่ากำหนดของกรมวิชาการเกษตรสำหรับไรแดงและไรขาว", "", [S66, I62],
      "safe2566 " + S66_LOC_MITE + "; insect2562 PDF หน้า 52 บรรทัด 1561-1565", V,
      "กรมวิชาการเกษตร (2566) กำหนดชั่วอายุขัยไรแดงและไรขาวประมาณ 14 วัน (ไรสี่ขา 12 วัน) เพื่อใช้ออกแบบรอบหมุนเวียนสาร "
      "และระบุว่าสารฆ่าไรที่ออกฤทธิ์นานกว่าชั่วอายุขัยใช้ได้ 1 ครั้งต่อรอบ; "
      "การเลี้ยงบนใบทุเรียน (2562) พบไข่ถึงตัวเต็มวัย 9.17 วัน (เพศผู้) และ 9.32 วัน (เพศเมีย) สั้นกว่า 14 วัน แต่ไม่รวมระยะก่อนวางไข่ (ดูแถวอ้างอิงถัดไป) | "
      + OWNER + " แอปใช้ 14 วันตาม doa_safe_2566", app="14"),
    r("african_red_mite", "generation", "9.17", "9.32", "", "บนใบทุเรียน ไข่ถึงตัวเต็มวัย ไม่รวมระยะก่อนวางไข่", "", [I62],
      "insect2562 PDF หน้า 52 บรรทัด 1561-1565", V,
      "แถวอ้างอิง ไม่ใช่ค่าที่แอปใช้ (is_app_value ว่าง): เพศผู้ 9.17 วัน เพศเมีย 9.32 วัน"),
    r("red_mite_oligonychus", "generation", "", "", "14", "ค่ากำหนดของกรมวิชาการเกษตรสำหรับไรแดงทั่วไป ไม่ใช่ผลศึกษาชนิดนี้", "", [S66], "safe2566 " + S66_LOC_MITE, V,
      INF + " จัดเป็นไรแดงตามชื่อสามัญและวงศ์ Tetranychidae จึงใช้ค่าไรแดงของกรมฯ ไม่พบข้อมูลชีววิทยาของชนิดนี้บนทุเรียน", app="14"),
    r("fiji_spider_mite", "generation", "", "", "14", "ค่ากำหนดของกรมวิชาการเกษตรสำหรับไรแดงทั่วไป ไม่ใช่ผลศึกษาชนิดนี้", "", [S66], "safe2566 " + S66_LOC_MITE, V,
      INF + " ไรแมงมุมสกุล Tetranychus จัดอยู่กลุ่มไรแดง จึงใช้ค่าไรแดงของกรมฯ ไม่พบข้อมูลชีววิทยาของชนิดนี้บนทุเรียน", app="14"),
    # ------------------------------------------------------------ เพลี้ยไฟชนิดอื่น
    r("melon_thrips", "generation", "", "", "14", "เพลี้ยไฟฝ้ายในกล้วยไม้ (ไม่ใช่ทุเรียน)", "", [S66], "PDF หน้า 235 บรรทัด 26051 (safe2566.txt)", V,
      "กรมวิชาการเกษตร (2566) ระบุว่ารอบอายุขัยของเพลี้ยไฟฝ้ายประมาณ 14 วัน ในตัวอย่างการหมุนเวียนสารในกล้วยไม้", app="14"),
]
for pid, note in [("flower_thrips_frankliniella", ""), ("bean_flower_thrips", ""), ("thrips_coloratus", ""), ("hawaiian_flower_thrips", "")]:
    ROWS.append(r(pid, "generation", "12", "20", "14", "ค่ากำหนดของกรมวิชาการเกษตรสำหรับเพลี้ยไฟทั่วไป ไม่ใช่ผลศึกษาชนิดนี้", "", [S66], "safe2566 " + S66_LOC_THRIPS, V,
                  S66_THRIPS + "; ไม่พบข้อมูลชีววิทยาของชนิดนี้บนทุเรียน", app="14"))
ROWS += [
    # ------------------------------------------------------------ หนอนเจาะสมอฝ้าย
    r("cotton_bollworm", "egg", "2", "3", "", "บนองุ่น (ไม่ใช่ทุเรียน)", "", [A57], "แมลงศัตรูไม้ผล 2557 PDF หน้า 107 บรรทัด 2846-2847 (บทองุ่น)", V,
      "บทส้ม (PDF หน้า 79) ระบุระยะไข่ 3 วัน"),
    r("cotton_bollworm", "nymph_or_larva", "14", "17", "16.3", "บนองุ่น (ไม่ใช่ทุเรียน)", "", [A57], "แมลงศัตรูไม้ผล 2557 PDF หน้า 108 บรรทัด 2855 (บทองุ่น)", V,
      "บทส้ม (PDF หน้า 79 บรรทัด 2089) ระบุระยะหนอน 15-24 วัน"),
    r("cotton_bollworm", "pupa", "10", "13", "10.9", "ในดินใต้ต้นองุ่น (ไม่ใช่ทุเรียน)", "", [A57], "แมลงศัตรูไม้ผล 2557 PDF หน้า 108 บรรทัด 2860 (บทองุ่น)", V,
      "บทส้ม (PDF หน้า 79 บรรทัด 2091) ระบุระยะดักแด้ 10-14 วัน"),
    r("cotton_bollworm", "adult", "7", "18", "", "บนองุ่น (ไม่ใช่ทุเรียน)", "", [A57], "แมลงศัตรูไม้ผล 2557 PDF หน้า 107 บรรทัด 2838-2839 (บทองุ่น)", V,
      "เพศเมีย 7-11 วัน (เฉลี่ย 8.1) เพศผู้ 7-18 วัน (เฉลี่ย 9.3); บทส้มระบุตัวเต็มวัย 7-12 วัน"),
    r("cotton_bollworm", "generation", "25", "40", "30", "ค่ากำหนดของกรมวิชาการเกษตรสำหรับหนอนผีเสื้อขนาดกลาง ซึ่งยกหนอนเจาะสมอฝ้ายเป็นตัวอย่าง", "", [S66],
      "safe2566 " + S66_LOC_CAT, V, "ค่านี้ระบุชื่อหนอนเจาะสมอฝ้ายโดยตรง แต่ไม่ได้ระบุพืช", app="30"),
    # ------------------------------------------------------------ แมลงค่อมทอง
    r("gold_dust_weevil", "egg", "7", "8", "", "ไข่ในดิน บทแมลงศัตรูเงาะ (ไม่ใช่ทุเรียน)", "", [A57], "แมลงศัตรูไม้ผล 2557 PDF หน้า 136 บรรทัด 3617-3618", V, ""),
    r("gold_dust_weevil", "nymph_or_larva", "22", "37", "", "หนอนกินรากในดิน บทแมลงศัตรูเงาะ (ไม่ใช่ทุเรียน)", "", [A57], "แมลงศัตรูไม้ผล 2557 PDF หน้า 136 บรรทัด 3619", V, ""),
    r("gold_dust_weevil", "pupa", "10", "15", "", "ในดิน บทแมลงศัตรูเงาะ (ไม่ใช่ทุเรียน)", "", [A57], "แมลงศัตรูไม้ผล 2557 PDF หน้า 136 บรรทัด 3620", V, ""),
    r("gold_dust_weevil", "adult", "240", "360", "", "บทแมลงศัตรูเงาะ (ไม่ใช่ทุเรียน)", "", [A57], "แมลงศัตรูไม้ผล 2557 PDF หน้า 136 บรรทัด 3616", V,
      "ต้นฉบับ: เพศผู้ 8 เดือน เพศเมีย 12 เดือน " + MONTH),
    r("gold_dust_weevil", "generation", "", "", "", "บทแมลงศัตรูเงาะ (ไม่ใช่ทุเรียน)", "", [A57, S66], "แมลงศัตรูไม้ผล 2557 PDF หน้า 136; safe2566 " + S66_LOC_CAT, V,
      "ไม่พบแหล่งที่ระบุความยาวรุ่นหรือจำนวนรุ่นต่อปี ระยะตัวเต็มวัยที่กินใบยาว 8-12 เดือน | " + OWNER_LONG, app="30", est=True),
    # ------------------------------------------------------------ เพลี้ยอ่อนดำส้ม
    r("black_citrus_aphid", "generation", "6", "21", "6", "บนส้ม ไข่ถึงตัวเต็มวัย 6 วันที่ 25 องศาเซลเซียส 3 สัปดาห์ที่ 15 องศาเซลเซียส (ไม่ใช่ทุเรียน)", "", [A57],
      "แมลงศัตรูไม้ผล 2557 PDF หน้า 83 บรรทัด 2237-2238 (บทส้ม)", V,
      "ย่อหน้านี้อยู่ใต้หัวข้อที่รวม Toxoptera citricida และ T. aurantii ไม่ได้แยกชนิด; อุณหภูมิในสวนตราดใกล้ 25 องศามากกว่า 15 องศา " + INF, app="6"),
    # ------------------------------------------------------------ 2026-12-11 owner "ใช่ทั้งหมด" Q39-Q40
    # (docs/research/interval-gaps-research.md หัวข้อ 4); replaces the earlier estimate rows of these two pests
    r("cotton_aphid", "generation", "", "", "10.4", "บนฝ้าย ห้องปฏิบัติการ 30 องศาเซลเซียส (ตุรกี ไม่ใช่ทุเรียน)", "", ["kersting1999_jae"],
      "Kersting et al. 1999 บทคัดย่อ (J. Appl. Entomol. 123(1): 23-27)", V,
      "Mean generation time 10.4 วันที่ 30 องศา (เพลี้ยอ่อนเพศเมียไม่มีปีก ออกลูกเป็นตัว ไม่มีระยะไข่; ระยะตัวอ่อน 4.1-4.5 วันที่ 30 องศา) "
      "อ่านเฉพาะบทคัดย่อ แหล่งเดียวที่ยืนยันตัวเลขได้ | คำตัดสินเจ้าของ Q40 11 ธ.ค. 2569: แอปใช้ 10 วัน (ปัดลงจาก 10.4 เดิมเป็นค่าประมาณ 14 วัน) "
      "ค่าสั้นลงทำให้สลับกลุ่มเร็วขึ้น", app="10"),
    r("coconut_scale", "generation", "35", "39.5", "35", "เพศเมีย ไข่ถึงเริ่มวางไข่ บนกล้ามะพร้าว ประมาณ 26 องศา (ฟิจิ) และบนมะม่วง 30 องศา (ปากีสถาน) ไม่ใช่ทุเรียน", "",
      ["ctahr_ckm_adestructor_2007", "salahuddin2015_pjz"],
      "CTAHR Crop Knowledge Master ส่วน life history (อ้าง Taylor 1935); Salahuddin et al. 2015 บทคัดย่อ", C,
      "ขัดกัน: CTAHR ระบุ 34-35 วัน (ประมาณ 26 องศา บนกล้ามะพร้าว) Salahuddin et al. (2015) พบเพศเมีย 39.5 วันที่ 30 องศา บนมะม่วง (อ่านเฉพาะบทคัดย่อ) "
      "| คำตัดสินเจ้าของ Q39 11 ธ.ค. 2569: แอปใช้ 35 วัน (ค่าสั้นกว่า) ค่าเดิมเป็นค่าประมาณที่ยืมจาก durian_scale ตอนนี้มีแหล่งรองรับ จึงไม่ใช่ค่าประมาณแล้ว", app="35"),
]

# Owner "ใช่ทั้งหมด" Q39 (11 Dec 2569): Lepidoptera and beetles whose real generation is longer than 30 days keep the
# 30-day rotation window (longer window = same group allowed longer = more resistance risk). The real length and its
# source are kept in notes (and source_ids) for information only. pest_id -> (note, [sources])
LONG_REAL = {
    "nettle_caterpillar_setora": ("Setora nitens บนปาล์มน้ำมัน ซาบาห์ (ต่างชนิด ต่างพืช): หนอน 39.1-42.2 วัน รังดักแด้ 17.6-39.7 วัน รวมอย่างน้อย 57 วัน ยังไม่รวมไข่ "
                                  "(kimura1978_jarq ตารางที่ 1 หน้า 54 PDF เป็น OCR)", ["kimura1978_jarq"]),
    "leafroller_homona": ("Homona coffearia บนชา ศรีลังกา (ต่างชนิด งานเก่า): ไข่ 6-11 หนอน 18-37 ดักแด้ 6-7.5 วัน วงจร 5-10 สัปดาห์ ผลบวกค่าต่ำสุด 30 วัน "
                          "(redmanking_homona หน้า 156-157)", ["redmanking_homona"]),
    "leafroller_adoxophyes": ("แหล่งข้อมูลขัดแย้งกัน: ไข่ถึงตัวเต็มวัย 33.2 วันที่ 25 องศา บนชา ญี่ปุ่น (minamikawa1953_tea บทคัดย่อ อาจเป็น A. honmai) "
                              "กับ 36.5 วัน (naturalis_tortricidae_aprivatana อ้าง Siu-King 1958 จีน)", ["minamikawa1953_tea", "naturalis_tortricidae_aprivatana"]),
    "tirathaba_fruit_borer": ("Tirathaba ต่างชนิด: T. rufivena บนหมาก ไข่ถึงตัวเต็มวัย 43.5 วันที่ 20 องศา 29.5 วันที่ 36 องศา (zhong2017_fe Table 1); "
                              "T. mundella 51.6 วันที่ 25 องศา อาหารเทียม (su2019_tmundella บทคัดย่อ); ที่ 28-30 องศาน่าจะ 30-35 วัน " + INF,
                              ["zhong2017_fe", "su2019_tmundella"]),
    "durian_seed_borer": ("ผลบวกจาก doa_insect_2562 PDF หน้า 18: ผีเสื้อออกถึงไข่ฟักประมาณ 10 + หนอนในผล 38 + ก่อนเข้าดักแด้ 8 + ดักแด้อย่างน้อย 30 วัน "
                          "= อย่างน้อยประมาณ 86 วัน แปรผันมาก ปีละ 1-2 รุ่น", [I62]),
    "durian_longhorn_borer": ("ผลบวกประมาณ 130 วัน: ไข่ 14 + หนอนอย่างน้อย 90 วัน (doa_insect_2562 PDF หน้า 43-44) + ดักแด้ 27.5 วัน "
                              "(mir2018_jer บทคัดย่อ บนหม่อน แคชเมียร์ ซึ่งรายงานวงจร 1 ปี); ตัวเต็มวัยวางไข่ต่อเนื่อง 4-6 เดือน รุ่นจึงซ้อนกัน "
                              "ไม่เหมาะใช้ความยาวรุ่นเป็นรอบสลับกลุ่ม", [I62, "mir2018_jer"]),
}
LONG_REAL_HEAD = ("ความยาวรุ่นจริงยาวกว่า 30 วัน (ข้อมูลประกอบเท่านั้น ไม่ใช่ค่าที่แอปใช้; คำตัดสินเจ้าของ Q39 11 ธ.ค. 2569 คงรอบสลับกลุ่ม 30 วัน "
                  "เพราะรอบยาวขึ้นทำให้ใช้กลุ่มเดิมได้นานขึ้น เสี่ยงดื้อยามากกว่า): ")


def add_long_real(rows):
    done = set()
    for row in rows:
        if row[0] in LONG_REAL and row[12] == "1":
            assert row[11] == "30", row[:2]
            note, srcs = LONG_REAL[row[0]]
            row[10] = row[10] + " | " + LONG_REAL_HEAD + note
            have = row[7].split(";")
            row[7] = ";".join(have + [s for s in srcs if s not in have])
            done.add(row[0])
    assert done == set(LONG_REAL), set(LONG_REAL) - done

# ------------------------------------------------------------ step 2 (2026-12-09): estimate rows
# Every insect or mite in pests.csv that has no app row gets an owner-approved estimate:
# Lepidoptera 30 days, every other insect or mite 14 days (owner decision 9 Dec 2569).
EST_NOTE = "ค่าประมาณ เจ้าของตัดสินใจ 9 ธ.ค. 2569"
EST_LEP = (" ไม่มีข้อมูลรุ่นของชนิดนี้ในแหล่งที่ตรวจ ใช้ 30 วันตามคำตัดสินสำหรับหนอนผีเสื้อ "
           "(ค่าเฉลี่ยหนอนผีเสื้อขนาดกลาง 30 วัน ช่วง 25-40 วัน ของ doa_safe_2566 " + S66_LOC_CAT + ") " + INF +
           " แอปต้องบอกลุงว่าเป็นค่าประมาณ")
EST_OTHER = (" ไม่มีข้อมูลรุ่นของชนิดนี้ในแหล่งที่ตรวจ ใช้ 14 วันตามคำตัดสินสำหรับแมลงและไรอื่น "
             "(ค่าเพลี้ยไฟเฉลี่ย 14 วัน และไรแดง 14 วัน ของ doa_safe_2566) " + INF + " แอปต้องบอกลุงว่าเป็นค่าประมาณ")
EST_LONG = {  # species whose order is known for long life cycles: flag, but keep the owner's 14 days
    "Coleoptera": " ข้อสังเกต: ด้วงชนิดอื่นในตารางนี้มีรุ่นยาวกว่า 14 วันมาก (gold_dust_weevil ระยะหนอน 22-37 วัน, durian_longhorn_borer หลายเดือน) "
                  "14 วันจึงน่าจะสั้นกว่ารุ่นจริง ซึ่งทำให้กติกาไม่เกิน 3 ครั้งต่อรุ่นหลวมกว่าความจริง เสนอให้เจ้าของพิจารณาใช้ 30 วันแบบ gold_dust_weevil " + INF,
    "coconut_scale": " ข้อสังเกต: เพลี้ยหอยเกล็ดทุเรียน (durian_scale) ในตารางนี้มีรุ่น 35-40 วัน 14 วันจึงน่าจะสั้นกว่ารุ่นจริงของเพลี้ยหอย "
                     "เสนอให้เจ้าของพิจารณา " + INF,
}

# Owner decision 11 Dec 2569: species with no generation data and a long-cycle order use a longer window.
OWNER_1112 = "เจ้าของตัดสินใจ 11 ธ.ค. 2569"
EST_OVERRIDE = {  # pest_id: (days, note)
    "leaf_beetle_aprosterna": ("30", "ด้วง"),
    "root_grub_leucopholis": ("30", "ด้วง"),
    "weevil_platytrachelus": ("30", "ด้วง"),
    # coconut_scale moved to an explicit sourced row (Q39, 11 Dec 2569)
}
EST_OVERRIDE_NOTE = {
    "ด้วง": (" ใช้ 30 วันแทน 14 วัน ค่าประมาณ ไม่มีข้อมูลรุ่นของชนิดนี้ในแหล่งที่ตรวจ "
             "ใช้ค่าเดียวกับด้วงชนิดอื่นในตารางนี้ (gold_dust_weevil และ durian_longhorn_borer ใช้ 30 วัน) " + INF +
             " แอปต้องบอกลุงว่าเป็นค่าประมาณ"),
    "เพลี้ยหอย": (" ใช้ 35 วันแทน 14 วัน ค่าประมาณ ไม่มีข้อมูลรุ่นของชนิดนี้ในแหล่งที่ตรวจ "
                  "ยืมค่ารุ่นสั้นสุดของเพลี้ยหอยเกล็ดทุเรียน (durian_scale 35-40 วันต่อรุ่น, doa_insect_2562 PDF หน้า 48 บรรทัด 1450-1451) " + INF +
                  " แอปต้องบอกลุงว่าเป็นค่าประมาณ"),
}

def estimate_rows(pests, rows):
    have = {x[0] for x in rows if x[12] == "1"}
    out = []
    for p in pests:
        if p["type"] not in ("แมลง", "ไร") or p["id"] in have:
            continue
        if p["id"] in EST_OVERRIDE:
            days, kind = EST_OVERRIDE[p["id"]]
            scale = kind == "เพลี้ยหอย"
            out.append(r(p["id"], "generation", "", "", "",
                         "ค่าประมาณตามคำตัดสินของเจ้าของ ไม่ใช่ข้อมูลของชนิดนี้", "", [I62] if scale else [A57, I62],
                         "insect2562 PDF หน้า 48 บรรทัด 1450-1451 (ค่าของ durian_scale)" if scale
                         else "ดูแถว gold_dust_weevil และ durian_longhorn_borer ในไฟล์นี้", V,
                         OWNER_1112 + EST_OVERRIDE_NOTE[kind], app=days, est=True))
            continue
        lep = p["pathogen_group_or_order"].startswith("Lepidoptera")
        note = EST_NOTE + (EST_LEP if lep else EST_OTHER)
        if not lep:
            note += EST_LONG.get(p["id"], EST_LONG.get(p["pathogen_group_or_order"].split(":")[0], ""))
        out.append(r(p["id"], "generation", "", "", "",
                     "ค่าประมาณตามคำตัดสินของเจ้าของ ไม่ใช่ข้อมูลของชนิดนี้", "", [S66],
                     "safe2566 " + (S66_LOC_CAT if lep else S66_LOC_THRIPS + "; " + S66_LOC_MITE), V,
                     note, app="30" if lep else "14", est=True))
    return out

# ------------------------------------------------------------ step 1 (2026-12-09): days_from_gen_start
# Days from egg laying to the first day of the stage the grower sees. The value is the sum of the
# preceding stages' days_min (days_typical when days_min is blank). The shortest sum is used because
# it puts the end of the generation latest, so uses of a group stay counted in the current generation
# longer (stricter for the "3 uses per generation" rule). Blank = the app counts a full generation from
# the day seen (the behaviour in the design doc before this column existed).
STAGE_ORDER = ["egg", "nymph_or_larva", "pupa", "adult"]
STAGE_TH = {"egg": "ไข่", "nymph_or_larva": "ตัวอ่อนหรือหนอน", "pupa": "ดักแด้", "adult": "ตัวเต็มวัย"}
DFS = "days_from_gen_start"

def _fmt(x):
    return ("%.1f" % x).rstrip("0").rstrip(".")

def fill_days_from_gen_start(rows):
    window = {x[0]: float(x[11]) for x in rows if x[12] == "1"}
    by = {}
    for x in rows:
        if x[1] in STAGE_ORDER:
            assert x[1] not in by.setdefault(x[0], {}), ("duplicate stage row", x[:2])
            by[x[0]][x[1]] = x
    for pid, st in by.items():
        W = window[pid]
        total, parts, missing = 0.0, [], None
        if "egg" not in st:
            missing = "ไม่มีแถวระยะไข่"
        for s in STAGE_ORDER:
            if s not in st:
                continue
            row = st[s]
            if s == "egg":
                row[14] = "0"
                add = DFS + " = 0 (วันวางไข่คือวันเริ่มรุ่น)"
            elif missing:
                add = DFS + " เว้นว่าง: " + missing + " แอปนับเต็มรุ่นจากวันที่เห็น"
            else:
                val = int(total)  # floor: the shorter offset is the safer one
                calc = " + ".join(parts) + " = " + _fmt(total) + " วัน"
                if val >= W:
                    add = (DFS + " เว้นว่าง: ผลรวมระยะก่อนหน้า " + calc + " ไม่น้อยกว่ารอบที่แอปใช้ " + _fmt(W) +
                           " วัน แปลว่าเมื่อเห็นระยะนี้รุ่นเดิมจบแล้วและรุ่นลูกกำลังเริ่ม แอปนับเต็มรุ่นจากวันที่เห็น " + INF)
                else:
                    row[14] = str(val)
                    add = (DFS + " = " + str(val) + ": ผลรวม days_min ของระยะก่อนหน้า (ใช้ days_typical เมื่อไม่มี days_min) " + calc +
                           " ปัดลง " + INF + " ใช้ค่าต่ำสุดเพราะทำให้วันจบรุ่นช้าที่สุด (เข้มกว่า) ตัวเลขแต่ละระยะมาจากแหล่งและพืชที่ระบุในแถวนั้น")
            row[10] = (row[10] + " | " if row[10] else "") + add
            d = row[2] if row[2] != "" else row[4]
            if d == "":
                if not missing:
                    missing = "ไม่มีอายุขั้นต่ำหรืออายุเฉลี่ยของระยะ" + STAGE_TH[s]
            else:
                total += float(d)
                parts.append(STAGE_TH[s] + " " + d)

def main():
    pests_rows = list(csv.DictReader(io.open(os.path.join(OUT, "pests.csv"), encoding="utf-8-sig")))
    ROWS.extend(estimate_rows(pests_rows, ROWS))
    add_long_real(ROWS)
    fill_days_from_gen_start(ROWS)
    for row in ROWS:
        assert len(row) == len(COLS), row[:2]
    used = set()
    for row in ROWS:
        key = (row[0], row[1])
        if key in STAGE_DESC and row[1] != "generation":
            assert key not in used, key
            used.add(key)
            row[15], row[16] = STAGE_DESC[key]
            assert len(row[15]) <= 60, (key, len(row[15]))
    assert used == set(STAGE_DESC), set(STAGE_DESC) - used
    path = os.path.join(OUT, "pest_life_cycle.csv")
    with io.open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, lineterminator="\r\n")
        w.writerow(COLS)
        for row in ROWS:
            assert len(row) == len(COLS), row[:2]
            assert row[1] in ("egg", "nymph_or_larva", "pupa", "adult", "generation"), row[:2]
            assert row[9] in (V, C, M), row[:2]
            if row[12]:
                assert row[1] == "generation" and float(row[11]) > 0, row[:2]
            w.writerow(row)
    # exactly one app row per pest that has a generation row
    from collections import Counter
    gen = {x[0] for x in ROWS if x[1] == "generation"}
    app = Counter(x[0] for x in ROWS if x[12] == "1")
    assert set(app) == gen and max(app.values()) == 1, (gen - set(app), app)
    # check pest ids exist
    pests = {x["id"] for x in csv.DictReader(io.open(os.path.join(OUT, "pests.csv"), encoding="utf-8-sig"))}
    srcs = {x["id"] for x in csv.DictReader(io.open(os.path.join(OUT, "sources.csv"), encoding="utf-8-sig"))}
    for row in ROWS:
        assert row[0] in pests, row[0]
        for s in filter(None, row[7].split(";")):
            assert s in srcs, s
    # every insect and mite has an app row; days_from_gen_start is shorter than that pest's window
    missing = [p["id"] for p in pests_rows if p["type"] in ("แมลง", "ไร") and p["id"] not in app]
    assert not missing, missing
    window = {x[0]: float(x[11]) for x in ROWS if x[12] == "1"}
    for row in ROWS:
        if row[14]:
            assert row[1] in STAGE_ORDER and float(row[14]) < window[row[0]], row[:2] + [row[14]]
    print("pest_life_cycle.csv", len(ROWS), "estimate rows added", len([x for x in ROWS if EST_NOTE in x[10]]),
          "days_from_gen_start values", len([x for x in ROWS if x[14]]))

if __name__ == "__main__":
    main()
