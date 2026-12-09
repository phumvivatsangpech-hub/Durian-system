# -*- coding: utf-8 -*-
import csv, sys
OK = "ยืนยันจากแหล่งที่เปิดอ่าน"
INDEX = "irac_web_pest_index_2026"
NOPAGE = "ตรวจแล้วไม่มีหน้า: ไม่อยู่ในรายชื่อ 55 รายการของหน้า Resistance information by pest (https://irac-online.org/pests/) ที่เปิดอ่านวันที่ 2026-12-09"

SPECIAL = {
 "cotton_bollworm": dict(
   url="https://irac-online.org/pests/helicoverpa-armigera/",
   groups="1A; 1B; 3A; 11A; 22A; 5 (ไม่ระบุพื้นที่); 6 (emamectin benzoate ไม่ระบุพื้นที่)",
   region="ทั่วโลก (Global) สำหรับ 1A 1B 3A 11A 22A; กลุ่ม 5 และ 6 หน้าไม่ได้ระบุพื้นที่; ไม่ได้ระบุประเทศไทย",
   rot="หน้า IRAC ไม่มีคำแนะนำการสลับเฉพาะชนิดนี้ (ลิงก์ไปโปสเตอร์ Lepidoptera MoA ซึ่งไม่ได้เปิดอ่านในรอบนี้)",
   src="irac_web_pest_harmigera_2026;" + INDEX,
   notes="IRAC: ข้อความหน้าเว็บระบุว่ามีรายงานการดื้อทั่วโลก ส่วนใหญ่ต่อคาร์บาเมต (1A) ออร์แกโนฟอสเฟต (1B) ไพรีทรอยด์ (3A) และ Bt (11A); ตารางเพิ่ม indoxacarb (22A) ทั่วโลก; "
         "หน้าเว็บระบุว่ากลุ่ม diamide (28) ยังไม่มีรายงานการดื้อ ณ เวลาที่เขียน; หน้าไม่แสดงวันที่ปรับปรุง; "
         "เอกสารอ้างอิงในหน้า (เช่น ออสเตรเลีย) ไม่ได้เปิดอ่าน; ในทุเรียน หนอนเจาะสมอฝ้ายเป็นศัตรูที่พบเป็นครั้งคราว (ดู pests.csv)"),
 "cotton_aphid": dict(
   url="https://irac-online.org/pests/aphis-gossypii/",
   groups="1A; 1B; 2A; 2B; 3A; 4A; 4C; 29",
   region="ทั่วโลก (Worldwide) สำหรับการดื้อแบบเมแทบอลิซึมต่อ 1A 1B 2A 2B 3A 4A; เอเชียตะวันออกเฉียงใต้ (South-East Asia) สำหรับการดื้อที่ตำแหน่งเป้าหมาย R81T ต่อ 4A และ 4C; "
          "เกาหลีใต้และสหรัฐอเมริกาสำหรับ flonicamid (29); โปสเตอร์ IRAC 2019: กลุ่ม 4 ในฝ้าย (ออสเตรเลีย จีน สหรัฐอเมริกา) และผัก (ญี่ปุ่น เกาหลี) flonicamid เฉพาะพริกในเกาหลี",
   rot="โปสเตอร์ IRAC Cotton Aphid (Sucking Pest WG, ธันวาคม 2019 version 3): แทบไม่มีหลักฐานการดื้อข้ามระหว่างกลุ่มกลไกที่ใช้คุมเพลี้ยอ่อนฝ้าย จึงแนะนำให้สลับกลุ่มกลไก; "
       "วางแผนล่วงหน้าและหลีกเลี่ยงการใช้กลุ่มเดิมติดต่อกัน (รวมการคลุกเมล็ด); เลือกสารที่ได้ผลในแต่ละจังหวะพ่น ถ้ามีศัตรูอื่นร่วมให้ใช้สารเฉพาะศัตรูแทนสารฤทธิ์กว้าง; "
       "ตรวจสถานการณ์การดื้อในพื้นที่และหลีกเลี่ยงสารที่ดื้อแล้ว; คำนึงถึงศัตรูธรรมชาติ โดยเฉพาะการพ่นต้นฤดู; ใช้พันธุ์ต้านทานและชีววิธี; ทำตามฉลาก; "
       "กลุ่ม 1 ดื้อแพร่หลายทั่วโลก ควรใช้เมื่อยืนยันแล้วว่ายังไวต่อคาร์บาเมตและออร์แกโนฟอสเฟตเท่านั้น; พื้นที่ที่มีรายงานดื้อกลุ่ม 4 ให้ใช้วิธีอื่นที่ไม่ได้รับผลจากการดื้อก่อน",
   src="irac_web_pest_agossypii_2026;irac_poster_agossypii_2019;" + INDEX,
   notes="ไม่มีข้อมูลเฉพาะประเทศไทย ข้อมูล R81T เป็นระดับภูมิภาคเอเชียตะวันออกเฉียงใต้; หน้าเว็บไม่แสดงวันที่ปรับปรุง; ตารางในโปสเตอร์ถอดข้อความได้ไม่เป็นระเบียบ จึงใช้เฉพาะข้อความบรรยาย; "
         "ในทุเรียน เพลี้ยอ่อนฝ้ายเป็นศัตรูที่พบเป็นครั้งคราว (ดู pests.csv)"),
 "bean_flower_thrips": dict(
   url="https://irac-online.org/pests/megalurothrips-sjostedti/",
   groups="",
   region="",
   rot="หน้า IRAC ไม่มีข้อมูลการดื้อและไม่มีคำแนะนำการสลับ",
   src="irac_web_pest_msjostedti_2026;" + INDEX,
   notes="หน้ามีเฉพาะชีววิทยาและเอกสารอ้างอิงเรื่องพันธุ์ถั่วพุ่มต้านทาน ไม่มีรายงานการดื้อสาร"),
}
NEAR = {
 "chili_thrips": "IRAC มีหน้า Scirtothrips perseae ซึ่งเป็นคนละชนิดกับ S. dorsalis ไม่ได้นำข้อมูลมาใช้",
 "flower_thrips_frankliniella": "pests.csv ระบุแค่ระดับสกุล (Frankliniella sp.) IRAC มีหน้า F. occidentalis และ F. fusca แต่ไม่รู้ว่าเป็นชนิดเดียวกันหรือไม่ จึงไม่ได้นำข้อมูลมาใช้",
 "durian_leafhopper": "IRAC มีหน้า Amrasca biguttula biguttula ซึ่งเป็นคนละชนิดกับ A. durianae ไม่ได้นำข้อมูลมาใช้",
 "fiji_spider_mite": "IRAC มีหน้า Tetranychus urticae ซึ่งเป็นคนละชนิดกับ T. fijiensis ไม่ได้นำข้อมูลมาใช้",
 "red_mite_oligonychus": "ไม่มีหน้าสกุล Oligonychus",
 "african_red_mite": "IRAC มีหน้า Panonychus citri และ P. ulmi ซึ่งเป็นคนละสกุลกับ Eutetranychus africanus ไม่ได้นำข้อมูลมาใช้",
 "melon_thrips": "IRAC มีหน้า Thrips tabaci และ Thrips parvispinus แต่ไม่มี Thrips palmi",
 "hawaiian_flower_thrips": "IRAC มีหน้า Thrips tabaci และ Thrips parvispinus แต่ไม่มี Thrips hawaiiensis",
 "thrips_coloratus": "IRAC มีหน้า Thrips tabaci และ Thrips parvispinus แต่ไม่มี Thrips coloratus",
}
COLS = ["pest_id", "scientific_name", "irac_page_url", "resistant_groups", "country_or_region", "rotation_guidance",
        "source_ids", "verification_status", "notes"]

pests_csv, out = sys.argv[1], sys.argv[2]
rows = []
for p in csv.DictReader(open(pests_csv, encoding="utf-8-sig")):
    if p["type"] not in ("แมลง", "ไร"):
        continue
    i = p["id"]
    if i in SPECIAL:
        s = SPECIAL[i]
        rows.append(dict(pest_id=i, scientific_name=p["scientific_name"], irac_page_url=s["url"], resistant_groups=s["groups"],
                         country_or_region=s["region"], rotation_guidance=s["rot"], source_ids=s["src"],
                         verification_status=OK, notes=s["notes"]))
    else:
        n = NOPAGE + ("; " + NEAR[i] if i in NEAR else "")
        rows.append(dict(pest_id=i, scientific_name=p["scientific_name"], irac_page_url="", resistant_groups="",
                         country_or_region="", rotation_guidance="", source_ids=INDEX, verification_status=OK, notes=n))
with open(out, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(rows)
print(len(rows), "rows;", sum(1 for r in rows if r["irac_page_url"]), "with IRAC page")
