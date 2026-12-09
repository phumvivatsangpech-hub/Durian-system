# -*- coding: utf-8 -*-
# ai_properties rows. PPDB = University of Hertfordshire Pesticide Properties DataBase, report pages
# fetched 2026-12-09. Values copied from PPDB fields (Description / Mode of action / Ecotoxicology).
import csv, sys

OK = "ยืนยันจากแหล่งที่เปิดอ่าน"
CONFLICT = "แหล่งข้อมูลขัดแย้งกัน"
MEM = "จากความจำ ยังไม่ได้ยืนยัน"
PPDB_URL = "https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/{}.htm"
NE_NOTE = ("ค่าพิษต่อศัตรูธรรมชาติใน PPDB เป็นผลทดสอบมาตรฐานยุโรป (ไรตัวห้ำ Typhlodromus pyri, แตนเบียน Aphidius, ด้วงเต่า, แมลงช้างปีกใส) "
           "ไม่ใช่ชนิดในสวนทุเรียนไทย ใช้เป็นแนวโน้มเท่านั้น")
DOA_BEE_4A = "กรมวิชาการเกษตร 2566 (หน้า 25): สารกลุ่ม 4 มีพิษสูงมากต่อผึ้ง ไม่ควรใช้ช่วงพืชออกดอกและมีผึ้งช่วยผสมเกสร"

# (id, ppdb_report, systemic_or_contact, plant_mobility, bee, natural_enemy, phyto, extra_src, status, notes)
D = []
def a(i, rep, sc, mob, bee, ne, phyto="", extra="", status=OK, notes="", updated=""):
    D.append(dict(i=i, rep=rep, sc=sc, mob=mob, bee=bee, ne=ne, phyto=phyto, extra=extra,
                  status=status, notes=notes, updated=updated))

a("thiamethoxam", 631, "ดูดซึม (PPDB: systemic insecticide) มีฤทธิ์ทั้งสัมผัสและกินตาย (contact and stomach action)", "",
  "PPDB: ผึ้ง (Apis mellifera) สัมผัส LD50 0.024 µg/ตัว สูง (High); กิน LD50 0.005 µg/ตัว สูง; ผึ้งชันโรง Trigona iridipennis สัมผัส LD50 0.0051 µg/ตัว สูง; " + DOA_BEE_4A,
  "PPDB: แตนเบียน Aphidius rhopalosiphi ตาย 100% ที่ 0.2 กก./เฮกตาร์; ไรตัวห้ำ Typhlodromus pyri ตาย 100% ที่ 0.2 กก./เฮกตาร์ (PPDB ไม่ได้ให้ระดับ)",
  extra="doa_safe_2566", updated="21/11/2026")
a("imidacloprid", 397, "ดูดซึม มีฤทธิ์สัมผัสและกินตาย (PPDB: Systemic with contact and stomach action)", "",
  "PPDB: ผึ้ง สัมผัส LD50 0.081 µg/ตัว สูง; กิน LD50 0.0037 µg/ตัว สูง; " + DOA_BEE_4A + "; กรมวิชาการเกษตร 2566 ตารางคำแนะนำ: มีพิษร้ายแรงต่อผึ้ง",
  "PPDB: แตนเบียน Aphidius สูง (LR50 0.022 ก./เฮกตาร์); ด้วงเต่า แมลงช้างปีกใส ไรตัวห้ำ ปานกลาง; ด้วงดิน ต่ำ",
  extra="doa_safe_2566", updated="21/11/2026")
a("dinotefuran", 1195, "ดูดซึม มีฤทธิ์สัมผัสและกินตาย (PPDB: Systemic, with contact and stomach action)", "",
  "PPDB: ผึ้ง สัมผัส LD50 >0.047 µg/ตัว สูง; กิน LD50 >0.023 µg/ตัว สูง; " + DOA_BEE_4A + "; กรมวิชาการเกษตร 2566 ตารางคำแนะนำ: มีพิษร้ายแรงต่อผึ้ง",
  "PPDB: แตนเบียน Aphidius ปานกลาง; ไรตัวห้ำ T. pyri ปานกลาง",
  extra="doa_safe_2566", updated="29/11/2026")
a("clothianidin", 171, "ดูดซึม (PPDB: Translaminar and root systemic activity)", "ซึมผ่านใบ (translaminar) และดูดซึมทางราก",
  "PPDB: ผึ้ง สัมผัส LD50 0.044 µg/ตัว สูง; กิน LD50 0.004 µg/ตัว สูง; ผึ้งบัมเบิลบีและผึ้งชนิดอื่น สูง; " + DOA_BEE_4A + "; กรมวิชาการเกษตร 2566 ตารางคำแนะนำ: มีพิษร้ายแรงต่อผึ้ง",
  "PPDB: แตนเบียน Aphidius ปานกลาง; ไรตัวห้ำ T. pyri ต่ำ; แมลงช้างปีกใสตาย 97% ที่ 60 ก./เฮกตาร์",
  extra="doa_safe_2566", updated="23/10/2026")
a("acetamiprid", 11, "ดูดซึม ซึมผ่านใบ มีฤทธิ์สัมผัสและกินตาย (PPDB: Systemic with translaminar activity having both contact and stomach action)", "ซึมผ่านใบ (translaminar)",
  "PPDB: ผึ้ง สัมผัส LD50 8.09 µg/ตัว ปานกลาง (Moderate); กิน LD50 14.53 µg/ตัว ปานกลาง; " + DOA_BEE_4A + "; กรมวิชาการเกษตร 2566 ตารางคำแนะนำ: มีพิษร้ายแรงต่อผึ้ง",
  "PPDB: ด้วงเต่า สูง; แตนเบียน Aphidius ปานกลาง; ไรตัวห้ำ T. pyri ปานกลาง",
  extra="doa_safe_2566", status=CONFLICT,
  notes="ขัดกันเรื่องระดับพิษต่อผึ้ง: PPDB จัดพิษเฉียบพลันต่อผึ้งระดับปานกลาง แต่กรมวิชาการเกษตร 2566 ระบุว่ามีพิษร้ายแรงต่อผึ้ง (ทั้งระดับกลุ่ม 4 และในตารางคำแนะนำ) ให้ถือคำเตือนของกรมวิชาการเกษตรเพื่อความปลอดภัย; เจ้าของโปรเจกต์ตัดสินใจ 9 ธ.ค. 2569: แอปใช้ระดับพิษต่อผึ้ง รุนแรง ตามกรมวิชาการเกษตร และต้องเตือนห้ามพ่นช่วงดอกบาน",
  updated="11/11/2026")
a("lambda_cyhalothrin", 415, "ไม่ดูดซึม ฤทธิ์สัมผัสและกินตาย มีฤทธิ์ไล่บ้าง (PPDB: Non-systemic, contact and stomach action. Some repellent properties)", "ไม่เคลื่อนย้ายในพืช (ไม่ดูดซึม)",
  "PPDB: ผึ้ง สัมผัส LD50 0.038 µg/ตัว สูง; กิน LD50 0.91 µg/ตัว สูง",
  "PPDB: ไรตัวห้ำ T. pyri สูง (LR50 0.0017 ก./เฮกตาร์); แตนเบียน Aphidius และแมลงช้างปีกใส ปานกลาง", updated="24/11/2026")
a("deltamethrin", 205, "ไม่ดูดซึม ฤทธิ์สัมผัสและกินตาย (PPDB: Non-systemic with contact and stomach action)", "ไม่เคลื่อนย้ายในพืช (ไม่ดูดซึม)",
  "PPDB: ผึ้ง สัมผัส LD50 0.0015 µg/ตัว สูง; กิน LD50 0.07 µg/ตัว สูง; ผึ้งชนิดอื่นที่ทดสอบ สูงทั้งหมด",
  "PPDB: ไรตัวห้ำ T. pyri สูง; ด้วงเต่า แมลงช้างปีกใส แตนเบียน Aphidius ปานกลาง", updated="19/11/2026")
a("beta_cyfluthrin", 74, "ไม่ดูดซึม ฤทธิ์สัมผัสและกินตาย (PPDB: Non-systemic with contact and stomach action)", "ไม่เคลื่อนย้ายในพืช (ไม่ดูดซึม)",
  "PPDB: ผึ้ง สัมผัส LD50 0.012 µg/ตัว สูง; กิน LD50 0.05 µg/ตัว สูง",
  "PPDB: ไรตัวห้ำ T. pyri สูง; แตนเบียน Aphidius และด้วงดิน ปานกลาง; ด้วงเต่า ER50 <0.3 ก./เฮกตาร์ (ไม่ได้ให้ระดับ)", updated="21/11/2026")
a("carbaryl", 115, "ฤทธิ์กินตายและสัมผัส ดูดซึมเล็กน้อย (PPDB: Stomach and contact activity with slight systemic properties)", "ดูดซึมเล็กน้อย",
  "PPDB: ผึ้ง สัมผัส LD50 0.14 µg/ตัว สูง; กิน LD50 >0.21 µg/ตัว สูง",
  "PPDB: แตนเบียน Aphidius สูง; แมลงช้างปีกใส ปานกลาง; ไรตัวห้ำ T. pyri ต่ำ",
  notes="PPDB ระบุว่าใช้ปลิดผลไม้ (fruit thinning) ได้ด้วย [อนุมาน] ควรระวังผลต่อการติดผล แหล่งไม่ได้ทดสอบในทุเรียน", updated="02/11/2026")
a("carbosulfan", 121, "ดูดซึม ฤทธิ์สัมผัสและกินตาย (PPDB: Systemic with contact and stomach action)", "",
  "PPDB: ผึ้ง สัมผัส LD50 0.18 µg/ตัว สูง; กิน LD50 1.04 µg/ตัว ปานกลาง",
  "PPDB: แตนเบียน Aphidius ตาย 100% และไรตัวห้ำ T. pyri ตาย 96% ที่ 0.12 กก./เฮกตาร์ (PPDB ไม่ได้ให้ระดับ)", updated="20/05/2026")
a("diazinon", 212, "ไม่ดูดซึม ฤทธิ์ทางการหายใจ สัมผัส และกินตาย (PPDB: Non-systemic with respiratory, contact and stomach action)", "ไม่เคลื่อนย้ายในพืช (ไม่ดูดซึม)",
  "PPDB: ผึ้ง สัมผัส LD50 0.13 µg/ตัว สูง; กิน LD50 0.09 µg/ตัว สูง; ผึ้งชันโรง Nannotrigona สูง",
  "PPDB: ไรตัวห้ำ T. pyri ปานกลาง; แมลงช้างปีกใสและแตนเบียน Aphidius ต่ำ", updated="23/10/2026")
a("malathion", 421, "ไม่ดูดซึม ฤทธิ์สัมผัส กินตาย และทางการหายใจ (PPDB: Broad-spectrum, non-systemic with contact, stomach and respiratory action)", "ไม่เคลื่อนย้ายในพืช (ไม่ดูดซึม)",
  "PPDB: ผึ้ง สัมผัส LD50 0.16 µg/ตัว สูง; กิน LD50 0.40 µg/ตัว สูง; ผึ้งชันโรง Trigona spinipes สูง",
  "PPDB: แตนเบียน Aphidius สูง; ไรตัวห้ำ T. pyri ปานกลาง",
  phyto="PPDB: เป็นพิษต่อไม้ประดับบางชนิด เช่น กล้วยไม้ เฟิร์น พิทูเนีย (Phytotoxic to some ornamentals including orchids, ferns and petunias) ไม่มีข้อมูลในทุเรียน",
  updated="19/11/2026")
a("chlorpyrifos", 154, "ไม่ดูดซึม ฤทธิ์สัมผัส ทางการหายใจ และกินตาย (PPDB: Non-systemic with contact, inhalation and stomach action)", "ไม่เคลื่อนย้ายในพืช (ไม่ดูดซึม)",
  "PPDB: ผึ้ง สัมผัส LD50 0.068 µg/ตัว สูง; กิน LD50 0.15 µg/ตัว สูง",
  "PPDB: แตนเบียน Aphidius colemani และด้วงดิน ปานกลาง; ไรตัวห้ำ T. pyri ต่ำ",
  notes="ห้ามใช้ในประเทศไทย ดูสถานะใน active_ingredients.csv เก็บข้อมูลไว้เพื่ออธิบายเท่านั้น", updated="20/11/2026")
a("fipronil", 316, "ฤทธิ์สัมผัสและกินตาย (PPDB: Broad-spectrum with contact and stomach action) PPDB ไม่ได้ระบุว่าดูดซึม", "",
  "PPDB: ผึ้ง สัมผัส LD50 0.0059 µg/ตัว สูง; กิน LD50 0.00417 µg/ตัว สูง; กรมวิชาการเกษตร 2566 ตารางคำแนะนำ: มีพิษร้ายแรงต่อผึ้ง",
  "PPDB: แตนเบียน Aphidius สูง; ไรตัวห้ำ T. pyri ปานกลาง; ด้วงดิน ต่ำ; ด้วงเต่าตาย 100% ที่ 100 ก./เฮกตาร์",
  extra="doa_safe_2566", updated="22/11/2026")
a("flonicamid", 321, "ดูดซึม เลือกทำลาย ฤทธิ์นาน (PPDB: Systemic, selective with long term activity) รบกวนการกิน", "",
  "PPDB: ผึ้ง สัมผัส LD50 >100 µg/ตัว ต่ำ (Low); กิน LD50 >60.5 µg/ตัว ปานกลาง",
  "PPDB: ไม่มีข้อมูลศัตรูธรรมชาติ", updated="05/12/2026")
a("buprofezin", 100, "ฤทธิ์สัมผัสและกินตาย (PPDB: Contact and stomach action) PPDB ไม่ได้ระบุว่าดูดซึม", "",
  "PPDB: ผึ้ง สัมผัส LD50 >200 µg/ตัว ต่ำ; กิน LD50 >163.5 µg/ตัว ต่ำ",
  "PPDB: แตนเบียน Aphidius ต่ำ; ไรตัวห้ำ T. pyri ต่ำ", updated="01/12/2026")
a("pymetrozine", 562, "เลือกทำลาย ยับยั้งพฤติกรรมการกินทางประสาทจนแมลงอดอาหาร (PPDB: Selective, neural inhibition of feeding behavior that eventually starves insect) PPDB ไม่ได้ระบุว่าดูดซึม", "",
  "PPDB: ผึ้ง สัมผัส LD50 >100 µg/ตัว ต่ำ; กิน LD50 >62.7 µg/ตัว ปานกลาง",
  "PPDB: แมลงช้างปีกใส แตนเบียน Aphidius colemani ไรตัวห้ำ T. pyri ด้วงดิน ต่ำทั้งหมด", updated="30/10/2026")
a("propargite", 547, "ไม่ดูดซึม ฤทธิ์สัมผัส (PPDB: Non-systemic with contact action)", "ไม่เคลื่อนย้ายในพืช (ไม่ดูดซึม)",
  "PPDB: ผึ้ง สัมผัส LD50 47.9 µg/ตัว ปานกลาง; กิน LD50 >100 µg/ตัว ต่ำ",
  "PPDB: แตนเบียน Aphidius ปานกลาง; ไรตัวห้ำ T. pyri ปานกลาง", updated="12/11/2026")
a("amitraz", 30, "ไม่ดูดซึม ฤทธิ์สัมผัสและทางการหายใจ (PPDB: Non-systemic having contact and respiratory action)", "ไม่เคลื่อนย้ายในพืช (ไม่ดูดซึม)",
  "PPDB: ผึ้ง สัมผัส LD50 50 µg/ตัว ปานกลาง; ไม่มีค่าทางกิน",
  "PPDB: แมลงช้างปีกใส อันตรายปานกลาง (Moderately harmful) ที่ 360 ก./เฮกตาร์; ไรตัวห้ำ T. pyri อันตราย (Harmful) ที่ 360 ก./เฮกตาร์", updated="14/05/2026")
a("hexythiazox", 385, "ไม่ดูดซึม ฤทธิ์สัมผัสและกินตาย (PPDB: Non-systemic with contact and stomach action) ใช้คุมไข่และตัวอ่อนไร", "ไม่เคลื่อนย้ายในพืช (ไม่ดูดซึม)",
  "PPDB: ผึ้ง สัมผัส LD50 >200 µg/ตัว ต่ำ; กิน LD50 >112 µg/ตัว ต่ำ",
  "PPDB: แตนเบียน Aphidius matricariae ต่ำ; ไรตัวห้ำ T. pyri ต่ำ; ด้วงดิน ต่ำ", updated="05/11/2026")
a("metalaxyl", 444, "ดูดซึม มีฤทธิ์รักษาและป้องกัน (PPDB: Systemic with curative and protective action) ยับยั้งการสร้างสปอร์แรงเจียมและการเจริญของเส้นใย", "",
  "PPDB: ผึ้ง สัมผัส LD50 200 µg/ตัว ต่ำ; กิน LD50 269 µg/ตัว ต่ำ",
  "PPDB: ไม่มีข้อมูลศัตรูธรรมชาติ",
  notes="FRAC (หน้า Phenylamides) แนะนำให้ใช้แบบป้องกัน ไม่ใช้แบบรักษาหรือกำจัด แม้ PPDB ระบุว่ามีฤทธิ์รักษา ดู moa_group_guide.csv แถว FRAC 4",
  extra="frac_web_pa_2026", updated="20/11/2026")
a("fosetyl_aluminium", 363, "ดูดซึม ดูดซึมทางใบและราก (PPDB: Systemic, absorbed through leaves and roots) ยับยั้งการงอกของสปอร์โดยขัดขวางการเจริญของเส้นใย", "ดูดซึมทางใบและราก",
  "PPDB: ผึ้ง สัมผัส LD50 >100 µg/ตัว ต่ำ; กิน LD50 >108.5 µg/ตัว ต่ำ",
  "PPDB: ด้วงเต่า แตนเบียน Aphidius ไรตัวห้ำ T. pyri ต่ำทั้งหมด", updated="25/11/2026")
a("phosphonic_acid", 1738, "PPDB (รายงาน Potassium phosphonates): ออกฤทธิ์ผสม ทั้งเป็นพิษโดยตรงต่อเชื้อและกระตุ้นภูมิต้านทานของพืช (Mixed mode ... direct toxicity to plant pathogens ... promotion of plants natural defences)", "",
  "PPDB (Potassium phosphonates): ผึ้ง กิน LD50 >145 µg/ตัว ต่ำ; ไม่มีค่าทางสัมผัส",
  "PPDB (คิดเป็น phosphonic acid): แตนเบียน Aphidius ต่ำ; ไรตัวห้ำ T. pyri ต่ำ",
  notes="PPDB ไม่มีรายงาน phosphonic acid โดยตรง ใช้รายงาน Potassium phosphonates (CAS 13492-26-7) แทน ผลิตภัณฑ์ในไทยอาจเป็นเกลือหรือรูปอื่น ให้ตรวจฉลาก; "
        "กรมวิชาการเกษตร 2562 แนะนำฉีดเข้าลำต้น (ดู active_ingredients.csv)", updated="19/11/2026")
a("copper_oxychloride", 177, "สัมผัส ป้องกัน (PPDB: A broad-spectrum and protectant copper fungicide) ทองแดงที่ถูกดูดซับรบกวนระบบเอนไซม์ของเชื้อ ออกฤทธิ์หลายตำแหน่ง", "",
  "PPDB: ผึ้ง สัมผัส LD50 44.3 µg/ตัว ปานกลาง; กิน LD50 12.1 µg/ตัว ปานกลาง",
  "PPDB: แตนเบียน Aphidius ต่ำ; ไรตัวห้ำ T. pyri ต่ำ", updated="15/11/2026")
a("copper_hydroxide", 175, "สัมผัส ป้องกัน (PPDB: Inorganic copper compound used to protect against ... fungal and bacterial diseases) ออกฤทธิ์หลายตำแหน่ง", "",
  "PPDB: ผึ้ง สัมผัส LD50 >44.46 µg/ตัว ปานกลาง; กิน LD50 49.0 µg/ตัว ปานกลาง",
  "PPDB: แตนเบียน Aphidius ปานกลาง; ไรตัวห้ำ T. pyri ต่ำ; แมลงช้างปีกใสตาย 55.6% ที่ 0.56 กก. Cu/เฮกตาร์", updated="04/11/2026")
a("cuprous_oxide", 176, "สัมผัส ป้องกัน ยับยั้งสปอร์และเชื้อไม่ให้เข้าเนื้อเยื่อพืช (PPDB: Protective, inhibiting fungal spores and pathogens from entering the host tissues) ออกฤทธิ์หลายตำแหน่งแบบไม่จำเพาะ", "",
  "PPDB (Copper I oxide): ผึ้ง สัมผัส LD50 >22.0 µg/ตัว ปานกลาง; กิน LD50 >116 µg/ตัว ต่ำ",
  "PPDB: แตนเบียน Aphidius ต่ำ; ไรตัวห้ำ T. pyri ต่ำ", updated="20/10/2026")
a("sulfur", 605, "สัมผัสและไอระเหย มีฤทธิ์ป้องกัน (PPDB: Broad-spectrum with contact and vapour action with protectant properties) ออกฤทธิ์หลายตำแหน่ง", "",
  "PPDB: ผึ้ง สัมผัส LD50 >100 µg/ตัว ต่ำ; กิน LD50 >106.8 µg/ตัว ต่ำ",
  "PPDB: แตนเบียน Aphidius ต่ำ; ไรตัวห้ำ T. pyri ต่ำ; ด้วงดิน ต่ำ",
  notes="PPDB ระบุว่าใช้เป็นสารป้องกันกำจัดเชื้อรา ปุ๋ยทางใบ และสารกำจัดไร", updated="01/12/2026")
a("mancozeb", 424, "ไม่ดูดซึม สัมผัส มีฤทธิ์ป้องกัน (PPDB: Broad-spectrum, non-systemic, contact with protective action) รบกวนเมแทบอลิซึมของไขมัน ออกฤทธิ์หลายตำแหน่ง", "ไม่เคลื่อนย้ายในพืช (ไม่ดูดซึม)",
  "PPDB: ผึ้ง สัมผัส LD50 >85.3 µg/ตัว ปานกลาง; กิน LD50 >110.0 µg/ตัว ต่ำ",
  "PPDB: ไรตัวห้ำ T. pyri ปานกลาง; แมลงช้างปีกใส แตนเบียน Aphidius ด้วงดิน ต่ำ", updated="18/11/2026")
a("carbendazim", 116, "ดูดซึม มีฤทธิ์รักษาและป้องกัน (PPDB: Systemic with curative and protectant activity) ยับยั้งการแบ่งเซลล์ (การรวมตัวของ beta-tubulin)", "",
  "PPDB: ผึ้ง สัมผัส LD50 >50 µg/ตัว ปานกลาง; กิน LD50 >100 µg/ตัว ต่ำ",
  "PPDB: แตนเบียน Aphidius ต่ำ; ไรตัวห้ำ T. pyri ปานกลาง",
  notes="PPDB ระบุว่าเป็นสารที่เกิดจากการสลายของสารอื่นได้ด้วย (เช่น เบโนมิล ตาม active_ingredients.csv และหมายเหตุ Codex)", updated="22/10/2026")
a("benomyl", 66, "ดูดซึม มีฤทธิ์ป้องกันและกำจัด (PPDB: Systemic with protectant and eradicant activity) มีฤทธิ์ฆ่าไข่ไรด้วย (ovicidal activity against mites)", "",
  "PPDB: ผึ้ง สัมผัส LD50 10 µg/ตัว ปานกลาง; ไม่มีค่าทางกิน",
  "PPDB: ไรตัวห้ำ T. pyri อันตราย (Harmful) ไม่ระบุค่า", updated="14/05/2026")
a("hexaconazole", 382, "ดูดซึม มีฤทธิ์ป้องกันและรักษา (PPDB: Broad-spectrum, systemic with protective and curative action) รบกวนการทำงานของเยื่อหุ้มเซลล์ ยับยั้งการสังเคราะห์สเตอรอล", "",
  "PPDB: ผึ้ง สัมผัส LD50 >100 µg/ตัว ต่ำ; กิน LD50 >100 µg/ตัว ต่ำ",
  "PPDB: แมลงช้างปีกใสและไรตัวห้ำ T. pyri ไม่เป็นอันตราย (Harmless) ที่ 120 ก./เฮกตาร์", updated="15/11/2026")
a("tebuconazole", 610, "ดูดซึม มีฤทธิ์ป้องกัน รักษา และกำจัด (PPDB: Systemic with protective, curative and eradicant action) ยับยั้งการสังเคราะห์สเตอรอล", "",
  "PPDB: ผึ้ง สัมผัส LD50 >200 µg/ตัว ต่ำ; กิน LD50 >83.05 µg/ตัว ปานกลาง",
  "PPDB: ด้วงเต่า ต่ำ; แตนเบียน Aphidius ปานกลาง; ไรตัวห้ำ T. pyri ปานกลาง", updated="03/12/2026")
a("flutriafol", 353, "ดูดซึม และมีฤทธิ์สัมผัส ป้องกันและกำจัด (PPDB: Broad-spectrum, systemic, contact action with eradicant and protective properties) ยับยั้งการสังเคราะห์สเตอรอล", "",
  "PPDB: ผึ้ง สัมผัส LD50 >50 µg/ตัว ปานกลาง; กิน LD50 >2.0 µg/ตัว ปานกลาง",
  "PPDB: แตนเบียน Aphidius ต่ำ; ไรตัวห้ำ T. pyri ต่ำ", updated="23/11/2026")
a("prochloraz", 536, "มีฤทธิ์ป้องกันและกำจัด (PPDB: Broad-spectrum with protectant and eradicant properties) รบกวนการทำงานของเยื่อหุ้มเซลล์ PPDB ไม่ได้ระบุว่าดูดซึม", "",
  "PPDB: ผึ้ง สัมผัส LD50 141.3 µg/ตัว ต่ำ; กิน LD50 >101 µg/ตัว ต่ำ",
  "PPDB: ด้วงเต่า ต่ำ; แตนเบียน Aphidius ปานกลาง; ไรตัวห้ำ T. pyri ปานกลาง", updated="22/10/2026")
a("azoxystrobin", 54, "ดูดซึม ซึมผ่านใบ มีฤทธิ์ป้องกัน และมีฤทธิ์รักษาและกำจัดเพิ่ม (PPDB: Systemic translaminar and protectant action having additional curative and eradicant properties)", "ซึมผ่านใบ (translaminar)",
  "PPDB: ผึ้ง สัมผัส LD50 >200 µg/ตัว ต่ำ; กิน LD50 >25 µg/ตัว ปานกลาง",
  "PPDB: แตนเบียน Aphidius ต่ำ; ไรตัวห้ำ T. pyri ต่ำ",
  notes="FRAC (หน้า QoI): ใช้ระยะแรกของโรค (แบบป้องกัน) และอย่าพึ่งฤทธิ์รักษาอย่างเดียว ดู moa_group_guide.csv แถว FRAC 11", extra="frac_web_qoi_2026", updated="07/12/2026")
a("trifloxystrobin", 664, "มีฤทธิ์ป้องกันและรักษา (PPDB: Broad-spectrum with preventative and curative action) ยับยั้งการหายใจ PPDB ไม่ได้ระบุว่าดูดซึม", "",
  "PPDB: ผึ้ง สัมผัส LD50 >200 µg/ตัว ต่ำ; กิน LD50 >200 µg/ตัว ต่ำ",
  "PPDB: ด้วงเต่า แมลงช้างปีกใส แตนเบียน Aphidius colemani ไรตัวห้ำ T. pyri ด้วงดิน ต่ำทั้งหมด", updated="18/11/2026")
a("pyraclostrobin", 564, "มีฤทธิ์ป้องกันและรักษา (PPDB: Protective and curative action) ยับยั้งการหายใจ PPDB ไม่ได้ระบุว่าดูดซึม", "",
  "PPDB: ผึ้ง สัมผัส LD50 >100 µg/ตัว ต่ำ; กิน LD50 >110 µg/ตัว ต่ำ",
  "PPDB: แตนเบียน Aphidius ปานกลาง; แมลงช้างปีกใส ไรตัวห้ำ T. pyri ด้วงดิน ต่ำ", updated="05/12/2026")
a("pyrazophos", 566, "ดูดซึม มีฤทธิ์ป้องกันและรักษา (PPDB: Systemic with protective and curative action) ยับยั้งการสังเคราะห์ฟอสโฟลิพิด", "",
  "PPDB: ผึ้ง สัมผัส LD50 >0.25 µg/ตัว จัดเป็นสูง (High); ไม่มีค่าทางกิน",
  "PPDB: ไม่มีข้อมูลศัตรูธรรมชาติ",
  notes="ค่า >0.25 µg/ตัว เป็นค่ามากกว่า (ขอบล่าง) PPDB จึงจัดเป็นสูงแบบระมัดระวัง; สถานะทะเบียนในไทยยังไม่ได้ตรวจ (ดู README เดิม)", updated="11/05/2026")
a("penthiopyrad", 1210, "มีฤทธิ์ป้องกันและรักษา (PPDB: Broad-spectrum, preventative and curative) ยับยั้งการทำงานของไมโทคอนเดรีย (SDHI) PPDB ไม่ได้ระบุว่าดูดซึม", "",
  "PPDB: ผึ้ง สัมผัส LD50 >500 µg/ตัว ต่ำ; กิน LD50 >500 µg/ตัว ต่ำ",
  "PPDB: แมลงช้างปีกใส แตนเบียน Aphidius ไรตัวห้ำ T. pyri ต่ำทั้งหมด", updated="01/11/2026")

NOT_DONE = {
 "petroleum_oil": "ยังไม่พบหลักฐานที่ตรวจสอบได้: PPDB มีรายงาน Paraffin oil หลายรายการแยกตาม CAS (เช่น Reports/1374, 1376, 878, 965) แต่ active_ingredients.csv ไม่ได้ระบุ CAS จึงเลือกรายงานที่ตรงไม่ได้ ควรตรวจ CAS จากฉลากผลิตภัณฑ์ก่อน; ข้อความเรื่องใบไหม้และห้ามใช้ร่วมกำมะถันใน active_ingredients.csv ยังเป็น [จากความจำ]",
 "trichoderma_spp": "ยังไม่พบหลักฐานที่ตรวจสอบได้: PPDB ไม่ครอบคลุมจุลินทรีย์ (มีฐานข้อมูลแยก BPDB ซึ่งยังไม่ได้เปิดอ่านในรอบนี้) และคุณสมบัติขึ้นกับสายพันธุ์ ข้อห้ามผสมกับสารเคมีในถังดู active_ingredients.csv (กรมวิชาการเกษตร 2562)",
 "bacillus_subtilis": "ยังไม่พบหลักฐานที่ตรวจสอบได้: PPDB ไม่ครอบคลุมจุลินทรีย์ (BPDB ยังไม่ได้เปิดอ่าน) คุณสมบัติขึ้นกับสายพันธุ์ ข้อห้ามผสมกับสารเคมีในถังดู active_ingredients.csv (กรมวิชาการเกษตร 2562)",
 "luminous_mushroom": "ยังไม่พบหลักฐานที่ตรวจสอบได้: แหล่งไม่ได้ระบุชนิดเห็ด จึงหาข้อมูลคุณสมบัติไม่ได้",
}

COLS = ["active_ingredient_id", "systemic_or_contact", "plant_mobility", "bee_toxicity", "natural_enemy_toxicity",
        "phytotoxicity_notes", "source_ids", "verification_status", "notes"]

def build(ids):
    by = {d["i"]: d for d in D}
    rows = []
    for i in ids:
        if i in by:
            d = by[i]
            src = "ppdb_%d" % d["rep"]
            if d["extra"]:
                src += ";" + d["extra"]
            notes = "PPDB ปรับปรุงล่าสุด %s; %s" % (d["updated"], NE_NOTE)
            if d["notes"]:
                notes = d["notes"] + "; " + notes
            rows.append(dict(active_ingredient_id=i, systemic_or_contact=d["sc"], plant_mobility=d["mob"],
                             bee_toxicity=d["bee"], natural_enemy_toxicity=d["ne"], phytotoxicity_notes=d["phyto"],
                             source_ids=src, verification_status=d["status"], notes=notes))
        else:
            rows.append(dict(active_ingredient_id=i, systemic_or_contact="", plant_mobility="", bee_toxicity="",
                             natural_enemy_toxicity="", phytotoxicity_notes="", source_ids="",
                             verification_status=MEM if i not in NOT_DONE else MEM,
                             notes=NOT_DONE.get(i, "ยังไม่ได้ทำ")))
    return rows

if __name__ == "__main__":
    ai_csv, out = sys.argv[1], sys.argv[2]
    ids = [r["id"] for r in csv.DictReader(open(ai_csv, encoding="utf-8-sig"))]
    rows = build(ids)
    extra = set(d["i"] for d in D) - set(ids)
    assert not extra, extra
    with open(out, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(rows)
    print(len(rows), "rows;", sum(1 for r in rows if r["source_ids"]), "with sources")
    for d in D:
        print("ppdb_%d,University of Hertfordshire (AERU),%s,PPDB report: %s,PPDB,%s,2026-12-09" % (d["rep"], d["updated"], d["i"], PPDB_URL.format(d["rep"])))
