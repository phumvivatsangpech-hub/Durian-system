# -*- coding: utf-8 -*-
# IRAC rows for moa_group_guide.csv. Source: IRAC MoA Classification v11.5 (Feb 2026)
# sections 4-7.4, Table notes a-i, Appendix 1-3. Text transcribed/translated by durian-expert.

IR = "irac_moa_v11_5_2026"
OK = "ยืนยันจากแหล่งที่เปิดอ่าน"
CONFLICT = "แหล่งข้อมูลขัดแย้งกัน"

NERVE = "IRAC ภาคผนวก 3: สารที่ออกฤทธิ์ต่อระบบประสาทและกล้ามเนื้อโดยทั่วไปออกฤทธิ์เร็ว (เป็นคำกล่าวระดับหมวด ไม่ได้ระบุรายกลุ่ม)"
GROWTH = "IRAC ภาคผนวก 3: สารที่ออกฤทธิ์ต่อการเจริญเติบโตและการพัฒนาโดยทั่วไปออกฤทธิ์ช้าถึงค่อนข้างช้า (คำกล่าวระดับหมวด)"
RESP = "IRAC ภาคผนวก 3: สารที่ออกฤทธิ์ต่อการหายใจระดับเซลล์โดยทั่วไปออกฤทธิ์เร็วถึงค่อนข้างเร็ว (คำกล่าวระดับหมวด)"
PROT = "IRAC ภาคผนวก 3: สารกดการสร้างโปรตีนเป้าหมายโดยทั่วไปออกฤทธิ์ค่อนข้างช้า (คำกล่าวระดับหมวด)"

RISK = "IRAC ไม่ได้กำหนดระดับความเสี่ยงรายกลุ่ม"
SUBRULE = ("IRAC ข้อ 7.4: โอกาสดื้อข้ามระหว่างกลุ่มย่อยในกลุ่มหลักเดียวกันสูงกว่าระหว่างกลุ่มหลัก "
           "ห้ามนับการเปลี่ยนกลุ่มย่อยเป็นการสลับ (ยกเว้นกรณีจำเป็นจริงตามคำแนะนำผู้เชี่ยวชาญท้องถิ่น และต้องไม่มีการดื้อข้าม)")
GEN_ROT = ("IRAC ข้อ 5: ไม่ใช้กลุ่มเดียวกันกับแมลงรุ่นถัดไป จัดการพ่นเป็นช่วง (spray window) ตามระยะพืชและชีววิทยาศัตรู "
           "ในช่วงเดียวกันพ่นกลุ่มเดิมได้หลายครั้ง แล้วช่วงถัดไปเปลี่ยนเป็นกลุ่มอื่น")
SEE_ALL = "ไม่มีกติกาเฉพาะกลุ่มนี้ในแหล่งที่ตรวจ ใช้กติกาทั่วไปในแถว IRAC ALL"
EXEMPT = ("IRAC ข้อ 5 และหมายเหตุตาราง f: สมาชิกในกลุ่มนี้เชื่อว่าไม่ได้ออกฤทธิ์ที่ตำแหน่งเป้าหมายร่วมกัน "
          "จึงสลับกันเองภายในกลุ่มได้ เว้นแต่มีเหตุให้คาดว่าดื้อข้าม")

def r(code, sub, name, target, effect, speed, cross, rot, limits=SEE_ALL, src=IR, status=OK, notes=""):
    return dict(moa_system="IRAC", group_code=code, subgroup=sub, group_name=name,
                target_site=target, effect_on_pest=effect, speed_of_action=speed,
                resistance_risk=RISK, cross_resistance_groups=cross,
                rotation_guidance=rot, max_applications_or_limits=limits,
                source_ids=src, verification_status=status, notes=notes)

IRAC_ROWS = [
r("ALL", "", "กติกาทั่วไปของ IRAC และกรมวิชาการเกษตร (ใช้กับทุกกลุ่มสารกำจัดแมลงและไร)",
  "", "", "",
  "IRAC ข้อ 4: สารที่โครงสร้างคล้ายกันมักออกฤทธิ์ที่ตำแหน่งเดียวกัน การดื้อที่ตำแหน่งเป้าหมายจึงมีความเสี่ยงสูงที่จะดื้อข้ามทั้งกลุ่ม; "
  "ข้อ 6: การดื้อแบบเพิ่มการย่อยสลายสาร (metabolic) การลดการซึมผ่าน หรือการเปลี่ยนพฤติกรรม อาจทำให้ดื้อข้ามได้มากกว่าหนึ่งกลุ่ม ถ้าทราบรูปแบบนี้ในพื้นที่ต้องปรับการสลับ; "
  "หมายเหตุตาราง a: สีของหมวดในตารางไม่ได้ใช้เพื่อการจัดการความต้านทาน ให้สลับตามหมายเลขกลุ่มเท่านั้น",
  "IRAC ข้อ 5: ไม่ใช้กลุ่มเดียวกันกับแมลงรุ่นถัดไป จัดการพ่นเป็นช่วงตามระยะพืชและชีววิทยาศัตรู ให้ทำตามคำแนะนำผู้เชี่ยวชาญท้องถิ่นเรื่องช่วงและจังหวะพ่น; "
  "ภาคผนวก 1 (ข้อความฉลากตัวอย่างของ CropLife ที่ IRAC อ้าง): ห้ามใช้กลุ่มเดียวกันกับศัตรูชนิดเดียวกันตลอดฤดู ช่วงพ่น (application window) คือระยะที่สารพ่นครั้งเดียวหรือติดกันยังมีฤทธิ์ หรือเท่ากับหนึ่งชั่วอายุของแมลง ถ้าไม่ทราบให้ใช้ประมาณ 30 วัน; "
  "ภาคผนวก 2: ใช้อัตราเต็มตามฉลาก (อัตราต่ำเร่งการดื้อ อัตราสูงเกินก็เพิ่มแรงคัดเลือก) เล็งหนอนวัยเล็ก ใช้ระดับเศรษฐกิจในพื้นที่ ถ้าพ่นแล้วไม่ได้ผลห้ามพ่นสารเดิมซ้ำ ให้เปลี่ยนกลุ่มที่ไม่มีการดื้อข้ามในพื้นที่ "
  "สารผสมเป็นทางแก้ระยะสั้นเท่านั้น ทุกส่วนผสมต้องต่างกลุ่มและใช้อัตราเต็ม เลือกสารที่รักษาแมลงที่มีประโยชน์ และผสมผสานวิธีเขตกรรมและชีววิธี; "
  "กรมวิชาการเกษตร 2566: ใช้สารกลุ่มหนึ่งในช่วง 1 ชั่วอายุของศัตรู แล้วช่วงถัดไปหลีกเลี่ยงกลุ่มเดิม ค่าเฉลี่ยชั่วอายุที่ใช้ออกแบบ: เพลี้ยไฟ 14 วัน หนอนผีเสื้อขนาดกลาง (เช่น หนอนกระทู้ หนอนเจาะสมอฝ้าย) 30 วัน และอาจต้องใช้ 2-3 กลุ่มใน 1 รอบ ไรแดงและไรขาว 14 วัน ไรสี่ขา 12 วัน "
  "สารฆ่าไรที่มีฤทธิ์นานกว่าชั่วอายุไรใช้ได้ 1 ครั้งต่อรอบการหมุนเวียน; "
  "กรมวิชาการเกษตร 2562 (แมลง-ไรศัตรูทุเรียน): การใช้สารกำจัดไรไม่ควรพ่นสารชนิดเดียวกันติดต่อกันเป็นเวลานาน ควรใช้สลับชนิดกัน และใช้เมื่อจำเป็นเท่านั้น",
  "IRAC ภาคผนวก 1 (ข้อความฉลากตัวอย่างของ CropLife): ในช่วงพ่นเดียวกันใช้กลุ่มเดิมได้หลายครั้ง แนะนำไม่เกิน 2 ครั้ง; "
  "กรมวิชาการเกษตร 2566: ใน 1 ชั่วอายุของแมลง ใช้สารกลุ่มใดกลุ่มหนึ่งไม่เกิน 3 ครั้ง",
  src=IR + ";doa_safe_2566;doa_insect_2562", status=CONFLICT,
  notes="ขัดกันเรื่องจำนวนครั้งสูงสุดของกลุ่มเดิมในหนึ่งช่วงพ่น: IRAC/CropLife แนะนำไม่เกิน 2 ครั้ง ส่วนกรมวิชาการเกษตร 2566 (หน้า 226-227) ให้ไม่เกิน 3 ครั้งใน 1 ชั่วอายุ; "
        "ช่วงพ่นเริ่มต้น 30 วันมาจาก IRAC/CropLife ส่วนค่าชั่วอายุรายศัตรู (14 วัน 30 วัน 12 วัน) มาจากกรมวิชาการเกษตร 2566 ซึ่งยกตัวอย่างจากพืชอื่น (กล้วยไม้ มะม่วง ฝ้าย) ไม่ใช่ทุเรียน; "
        "กรมวิชาการเกษตร 2566 หน้า 227 เขียน 'สารกลุ่ม 2A ฟิโพรนิล' แต่ IRAC v11.5 จัดฟิโพรนิลเป็น 2B ให้ใช้ตาม IRAC"),

r("1", "1A Carbamates; 1B Organophosphates", "Acetylcholinesterase (AChE) inhibitors",
  "ยับยั้งเอนไซม์อะเซทิลโคลีนเอสเทอเรส (AChE) ซึ่งหยุดการทำงานของสารสื่อประสาทอะเซทิลโคลีนที่จุดประสานประสาท (ระบบประสาท)",
  "ระบบประสาทถูกกระตุ้นมากเกินไป (hyperexcitation)", NERVE,
  "1A กับ 1B ออกฤทธิ์ที่ตำแหน่งเดียวกัน " + SUBRULE, GEN_ROT),
r("2", "2A Cyclodiene organochlorines; 2B Phenylpyrazoles (Fiproles)", "GABA-gated chloride channel blockers",
  "ปิดกั้นช่องคลอไรด์ที่ควบคุมด้วย GABA (GABA เป็นสารสื่อประสาทยับยั้งหลักในแมลง) (ระบบประสาท)",
  "ระบบประสาทถูกกระตุ้นมากเกินไปและชัก", NERVE,
  SUBRULE + "; [อนุมาน] กลุ่ม 30 ออกฤทธิ์ที่ช่องคลอไรด์ GABA เช่นกันแต่เป็นการปรับแบบ allosteric และ IRAC จัดเป็นกลุ่มหลักต่างกัน แหล่งไม่ได้ระบุว่าดื้อข้ามกับกลุ่ม 2",
  GEN_ROT),
r("3", "3A Pyrethroids, Pyrethrins; 3B DDT, Methoxychlor", "Sodium channel modulators",
  "ทำให้ช่องโซเดียมของเส้นประสาทค้างเปิด (ช่องโซเดียมใช้ส่งกระแสประสาทไปตามแกนประสาท)",
  "ระบบประสาทถูกกระตุ้นมากเกินไป บางกรณีเกิดการปิดกั้นการส่งกระแสประสาท", NERVE,
  SUBRULE + "; IRAC หมายเหตุ 3A และ 3B: DDT ไม่ใช้ในการเกษตรแล้ว ใช้เฉพาะควบคุมพาหะนำโรคคน เช่น ยุง", GEN_ROT),
r("4", "4A Neonicotinoids; 4B Nicotine; 4C Sulfoximines; 4D Butenolides; 4E Mesoionics; 4F Pyridylidenes",
  "Nicotinic acetylcholine receptor (nAChR) competitive modulators",
  "จับที่ตำแหน่งของอะเซทิลโคลีนบนตัวรับนิโคตินิกอะเซทิลโคลีน (nAChR) ในระบบประสาทส่วนกลาง",
  "อาการตั้งแต่ถูกกระตุ้นมากเกินไปจนถึงซึมและเป็นอัมพาต", NERVE,
  "IRAC ข้อ 7.4 หมายเหตุ 4A-4F: เชื่อว่ามีตำแหน่งเป้าหมายเดียวกัน แต่หลักฐานปัจจุบันชี้ว่าความเสี่ยงดื้อข้ามแบบ metabolic ระหว่างกลุ่มย่อยต่ำ; "
  "อย่างไรก็ตามกติกาทั่วไปข้อ 7.4 ยังให้หลีกเลี่ยงการสลับระหว่างกลุ่มย่อย ให้นับเป็นกลุ่ม 4 เดียวกัน", GEN_ROT),
r("5", "Spinosyns", "Nicotinic acetylcholine receptor (nAChR) allosteric modulators – Site I",
  "กระตุ้นตัวรับ nAChR แบบ allosteric ที่ตำแหน่ง Site I (คนละตำแหน่งกับกลุ่ม 32 Site II)",
  "ระบบประสาทถูกกระตุ้นมากเกินไป", NERVE,
  "แหล่งไม่ได้ระบุกลุ่มที่ดื้อข้าม", GEN_ROT),
r("6", "Avermectins, Milbemycins", "Glutamate-gated chloride channel (GluCl) allosteric modulators",
  "กระตุ้นช่องคลอไรด์ที่ควบคุมด้วยกลูตาเมต (GluCl) แบบ allosteric (ระบบประสาทและกล้ามเนื้อ)",
  "เป็นอัมพาต", NERVE,
  "IRAC หมายเหตุตาราง i: มีหลักฐานการดื้อข้ามระหว่างไดโคฟอล โบรโมโพรพิเลต (กลุ่ม UN) กับอะบาเมกติน (กลุ่ม 6) ห้ามใช้ต่อกันในโปรแกรมหมุนเวียน", GEN_ROT),
r("7", "7A Juvenile hormone analogues; 7B Fenoxycarb; 7C Pyriproxyfen", "Juvenile hormone receptor modulators (ภาคผนวก 3: Juvenile hormone mimics)",
  "เลียนแบบฮอร์โมนวัยอ่อน (juvenile hormone) (ควบคุมการเจริญเติบโต)",
  "เมื่อใช้ในวัยก่อนเปลี่ยนรูปร่าง จะรบกวนและขัดขวางการเปลี่ยนรูปร่าง (metamorphosis)", GROWTH,
  SUBRULE, GEN_ROT),
r("8", "8A Alkyl halides; 8B Chloropicrin; 8C Fluorides; 8D Borates; 8E Tartar emetic; 8F Methyl isothiocyanate generators",
  "Miscellaneous non-specific (multi-site) inhibitors",
  "ยับยั้งหลายตำแหน่งแบบไม่จำเพาะ", "", "",
  EXEMPT, EXEMPT, notes="กลุ่มนี้ส่วนใหญ่เป็นสารรมและสารใช้ในดิน"),
r("9", "9B Pyridine azomethine derivatives; 9D Pyropenes", "Chordotonal organ TRPV channel modulators",
  "จับและรบกวนการเปิดปิดของช่อง TRPV (Nan-Iav) ในอวัยวะรับความรู้สึกแบบยืด (chordotonal organ) ซึ่งใช้รับเสียง แรงโน้มถ่วง การทรงตัว ความเร่ง และการรับรู้ตำแหน่งร่างกาย",
  "รบกวนการกินอาหารและพฤติกรรมอื่น", NERVE,
  SUBRULE + "; IRAC ภาคผนวก 3: กลุ่ม 29 และ 36 ออกฤทธิ์ที่อวัยวะเดียวกันแต่คนละตำแหน่ง (36 ไม่ได้ออกฤทธิ์ที่ TRPV หรือ nicotinamidase)", GEN_ROT),
r("10", "10A Clofentezine, Diflovidazin, Hexythiazox; 10B Etoxazole", "Mite growth inhibitors affecting CHS1",
  "ยับยั้งเอนไซม์ที่เร่งการต่อสายไคติน (CHS1) (ควบคุมการเจริญเติบโต)",
  "", GROWTH,
  "IRAC ข้อ 7.4 หมายเหตุ 10A: เฮกซีไทอะซอกซ์จัดอยู่กับโคลเฟนเตซีนเพราะดื้อข้ามกัน แม้โครงสร้างต่างกัน; " + SUBRULE + "; [อนุมาน] กลุ่ม 15 ยับยั้ง CHS1 เช่นกันแต่ IRAC จัดเป็นกลุ่มหลักต่างกัน แหล่งไม่ได้ระบุว่าดื้อข้ามกัน", GEN_ROT),
r("11", "11A Bacillus thuringiensis and the insecticidal proteins they produce; 11B Bacillus sphaericus",
  "Microbial disruptors of insect midgut membranes",
  "โปรตีนพิษจับกับตัวรับบนเยื่อหุ้มทางเดินอาหารส่วนกลางของแมลง แล้วทำให้เกิดรู",
  "เสียสมดุลไอออนและติดเชื้อในกระแสเลือด (septicemia)", "",
  "IRAC ข้อ 7.4 หมายเหตุ 11A: ผลิตภัณฑ์ Bt ที่มุ่งเป้าแมลงต่างอันดับกันใช้ร่วมกันได้โดยไม่เสียการจัดการความต้านทาน การสลับระหว่างผลิตภัณฑ์ Bt บางชนิดอาจช่วยกับศัตรูบางชนิด ให้ดูคำแนะนำของผลิตภัณฑ์",
  GEN_ROT, notes="IRAC: แนวทางจัดการความต้านทานของพืช Bt ดัดแปลงพันธุกรรมไม่ได้อิงการสลับกลุ่ม"),
r("12", "12A Diafenthiuron; 12B Organotin miticides; 12C Propargite; 12D Tetradifon", "Inhibitors of mitochondrial ATP synthase",
  "ยับยั้งเอนไซม์สังเคราะห์ ATP ในไมโทคอนเดรีย (เมแทบอลิซึมพลังงาน)", "", RESP,
  SUBRULE, GEN_ROT,
  notes="IRAC ระดับหลักฐาน: สารมีผลต่อโปรตีนนี้ แต่ยังไม่ชัดว่าเป็นสาเหตุของฤทธิ์ฆ่าแมลง; FRAC กลุ่ม 30 (organotin ฆ่าเชื้อรา) ยับยั้ง ATP synthase เช่นกัน"),
r("13", "Pyrroles (Chlorfenapyr); Dinitrophenols (DNOC); Sulfluramid",
  "Uncouplers of oxidative phosphorylation via disruption of the proton gradient",
  "ตัดวงจรความต่างของโปรตอนในไมโทคอนเดรีย (protonophore) ทำให้สังเคราะห์ ATP ไม่ได้", "", RESP,
  EXEMPT, EXEMPT),
r("14", "Nereistoxin analogues", "Nicotinic acetylcholine receptor (nAChR) channel blockers",
  "ปิดกั้นช่องไอออนของตัวรับ nAChR", "ระบบประสาทถูกปิดกั้นและเป็นอัมพาต", NERVE,
  "แหล่งไม่ได้ระบุกลุ่มที่ดื้อข้าม", GEN_ROT,
  notes="คาร์แทปอยู่ใน FRAC U19 ด้วย (FRAC 2026: ไม่ดื้อข้ามกับ DMI QoI SDHI); IRAC ระดับหลักฐาน: สารมีผลต่อโปรตีนนี้ แต่ยังไม่ชัดว่าเป็นสาเหตุของฤทธิ์"),
r("15", "Benzoylureas", "Inhibitors of chitin biosynthesis affecting CHS1",
  "ยับยั้งเอนไซม์ที่เร่งการต่อสายไคติน (CHS1)", "", GROWTH,
  "[อนุมาน] กลุ่ม 10 ยับยั้ง CHS1 เช่นกัน แหล่งไม่ได้ระบุว่าดื้อข้ามกัน", GEN_ROT),
r("16", "Buprofezin", "Inhibitors of chitin biosynthesis, type 1",
  "กลไกยังไม่ทราบสมบูรณ์ นำไปสู่การยับยั้งการสร้างไคตินในแมลงหลายชนิด รวมทั้งแมลงหวี่ขาว", "", GROWTH,
  "แหล่งไม่ได้ระบุกลุ่มที่ดื้อข้าม", GEN_ROT),
r("17", "Cyromazine", "Moulting disruptors, Dipteran",
  "กลไกยังไม่ทราบสมบูรณ์", "รบกวนการลอกคราบ", GROWTH, "แหล่งไม่ได้ระบุกลุ่มที่ดื้อข้าม", GEN_ROT),
r("18", "Diacylhydrazines", "Ecdysone receptor agonists",
  "เลียนแบบฮอร์โมนลอกคราบ ecdysone (จับตัวรับ ecdysone)", "ชักนำให้ลอกคราบก่อนเวลา", GROWTH,
  "แหล่งไม่ได้ระบุกลุ่มที่ดื้อข้าม", GEN_ROT),
r("19", "Amitraz", "Octopamine receptor agonists",
  "กระตุ้นตัวรับออกโทพามีน (ออกโทพามีนในแมลงเทียบได้กับอะดรีนาลีน)", "ถูกกระตุ้นมากเกินไป", NERVE,
  "แหล่งไม่ได้ระบุกลุ่มที่ดื้อข้าม", GEN_ROT),
r("20", "20A Hydramethylnon; 20B Acequinocyl; 20C Fluacrypyrim; 20D Bifenazate",
  "Mitochondrial complex III electron transport inhibitors – Qo site",
  "ยับยั้งการขนส่งอิเล็กตรอนที่ complex III ตำแหน่ง Qo ของไมโทคอนเดรีย", "เซลล์ใช้พลังงานไม่ได้", RESP,
  "IRAC หมายเหตุตาราง h: ไบฟีนาเซต (20D) ออกฤทธิ์ที่ Qo และการกลายพันธุ์ที่ดื้อไบฟีนาเซตบางแบบทำให้ดื้อข้ามกับอะซีควิโนซิล (20B) ส่วนตำแหน่งออกฤทธิ์ของฟลูอะคริไพริมและไฮดราเมทิลนอนยังไม่ได้ยืนยัน; " + SUBRULE,
  GEN_ROT, notes="[อนุมาน] FRAC กลุ่ม 11 (QoI ฆ่าเชื้อรา) ออกฤทธิ์ที่ Qo ของ complex III เช่นกัน แต่ IRAC และ FRAC ไม่ได้ระบุการดื้อข้ามระหว่างระบบ"),
r("21", "21A METI acaricides and insecticides; 21B Rotenone", "Mitochondrial complex I electron transport inhibitors",
  "ยับยั้งการขนส่งอิเล็กตรอนที่ complex I ของไมโทคอนเดรีย", "เซลล์ใช้พลังงานไม่ได้", RESP,
  SUBRULE, GEN_ROT,
  notes="สาร 21A บางตัว (fenazaquin, fenpyroximate, tolfenpyrad) อยู่ใน FRAC กลุ่ม 39 ด้วย ถ้าแอปนับทั้งสองระบบ สารเดียวกันต้องไม่นับเป็นการสลับ"),
r("22", "22A Oxadiazines (Indoxacarb); 22B Semicarbazones (Metaflumizone)", "Voltage-dependent sodium channel blockers",
  "ปิดกั้นช่องโซเดียมที่ขึ้นกับศักย์ไฟฟ้า", "ระบบประสาทหยุดทำงานและเป็นอัมพาต", NERVE,
  "IRAC ข้อ 7.4 หมายเหตุ 22A และ 22B: เชื่อว่ามีตำแหน่งเป้าหมายเดียวกัน แต่ความเสี่ยงดื้อข้ามแบบ metabolic ระหว่างกลุ่มย่อยต่ำ; กติกาทั่วไปยังให้หลีกเลี่ยงการสลับระหว่างกลุ่มย่อย", GEN_ROT),
r("23", "Tetronic and Tetramic acid derivatives", "Inhibitors of acetyl-CoA carboxylase",
  "ยับยั้งเอนไซม์ acetyl-CoA carboxylase ขั้นแรกของการสังเคราะห์ไขมัน", "แมลงตาย", GROWTH,
  "แหล่งไม่ได้ระบุกลุ่มที่ดื้อข้าม", GEN_ROT),
r("24", "24A Phosphides; 24B Cyanides", "Mitochondrial complex IV electron transport inhibitors",
  "ยับยั้งการขนส่งอิเล็กตรอนที่ complex IV", "เซลล์ใช้พลังงานไม่ได้", RESP, SUBRULE, GEN_ROT,
  notes="สารในกลุ่มนี้เป็นสารรม"),
r("25", "25A Beta-ketonitrile derivatives; 25B Carboxanilides", "Mitochondrial complex II electron transport inhibitors",
  "ยับยั้งการขนส่งอิเล็กตรอนที่ complex II", "เซลล์ใช้พลังงานไม่ได้", RESP,
  "IRAC ข้อ 7.4 หมายเหตุ 25A และ 25B: เชื่อว่ามีตำแหน่งเป้าหมายเดียวกัน แต่ความเสี่ยงดื้อข้ามแบบ metabolic ระหว่างกลุ่มย่อยต่ำ; กติกาทั่วไปยังให้หลีกเลี่ยงการสลับระหว่างกลุ่มย่อย", GEN_ROT,
  notes="[อนุมาน] FRAC กลุ่ม 7 (SDHI) ออกฤทธิ์ที่ complex II เช่นกัน แหล่งไม่ได้ระบุการดื้อข้ามระหว่างระบบ"),
r("28", "Diamides", "Ryanodine receptor modulators",
  "กระตุ้นตัวรับไรยาโนดีนในกล้ามเนื้อ (ควบคุมการปล่อยแคลเซียมภายในเซลล์)", "กล้ามเนื้อหดตัวและเป็นอัมพาต", NERVE,
  "แหล่งไม่ได้ระบุกลุ่มที่ดื้อข้าม", GEN_ROT),
r("29", "Flonicamid", "Chordotonal organ nicotinamidase inhibitors",
  "ยับยั้งเอนไซม์ nicotinamidase ซึ่งย่อยสลายนิโคตินาไมด์ (สารปรับช่อง TRPV ในตัวแมลง) ทำให้อวัยวะรับความรู้สึกแบบยืดทำงานผิดปกติ",
  "รบกวนการกินอาหารและพฤติกรรมอื่น", NERVE,
  "IRAC ภาคผนวก 3: กลุ่ม 9 และ 36 ออกฤทธิ์ที่อวัยวะเดียวกันแต่คนละตำแหน่ง แหล่งไม่ได้ระบุว่าดื้อข้ามกัน", GEN_ROT),
r("30", "Isoxazolines; Meta-diamides", "GABA-gated chloride channel allosteric modulators",
  "ยับยั้งช่องคลอไรด์ที่ควบคุมด้วย GABA แบบ allosteric", "ระบบประสาทถูกกระตุ้นมากเกินไปและชัก", NERVE,
  "[อนุมาน] เป้าหมายเป็นช่องเดียวกับกลุ่ม 2 แต่ IRAC จัดเป็นกลุ่มหลักต่างกัน แหล่งไม่ได้ระบุว่าดื้อข้าม", GEN_ROT),
r("31", "Granuloviruses (GVs); Nucleopolyhedroviruses (NPVs)", "Baculoviruses (Host-specific occluded pathogenic viruses)",
  "โปรตีน PIF ของไวรัสจับเป้าหมายบนเซลล์ทางเดินอาหารส่วนกลาง (เป้าหมายยังไม่ทราบ เชื่อว่าจำเพาะต่อไวรัสแต่ละชนิด)",
  "ติดเชื้อและตายในที่สุด", "",
  "IRAC หมายเหตุตาราง g: ไวรัสที่มุ่งเป้าแมลงต่างอันดับกันใช้ร่วมกันได้ การสลับไวรัสบางชนิดอาจช่วยกับศัตรูบางชนิด ให้ดูคำแนะนำของผลิตภัณฑ์", GEN_ROT,
  notes="มี Helicoverpa armigera NPV ในรายชื่อ"),
r("32", "GS-omega/kappa HXTX-Hv1a peptide", "Nicotinic acetylcholine receptor (nAChR) allosteric modulators – Site II",
  "กระตุ้นตัวรับ nAChR แบบ allosteric ที่ Site II (คนละตำแหน่งกับกลุ่ม 5)", "ระบบประสาทถูกกระตุ้นมากเกินไป", NERVE,
  "แหล่งไม่ได้ระบุกลุ่มที่ดื้อข้าม", GEN_ROT),
r("33", "Acynonapyr", "Calcium-activated potassium channel (KCa2) modulators",
  "ปรับช่องโพแทสเซียมที่กระตุ้นด้วยแคลเซียม (KCa2) ในทางลบ", "ระบบประสาทถูกกระตุ้นมากเกินไปและชัก", NERVE,
  "แหล่งไม่ได้ระบุกลุ่มที่ดื้อข้าม", GEN_ROT),
r("34", "Flometoquin", "Mitochondrial complex III electron transport inhibitors – Qi site",
  "ยับยั้งการขนส่งอิเล็กตรอนที่ complex III ตำแหน่ง Qi (คนละตำแหน่งกับกลุ่ม 20)", "เซลล์ใช้พลังงานไม่ได้", RESP,
  "แหล่งไม่ได้ระบุกลุ่มที่ดื้อข้าม", GEN_ROT),
r("35", "Ribonucleic acids (RNA): Ledprona, Vadescana", "RNA interference mediated target suppressors",
  "กระตุ้นกลไก RNAi ลด mRNA เป้าหมาย ทำให้โปรตีนนั้นลดลง", "", PROT,
  "แหล่งไม่ได้ระบุกลุ่มที่ดื้อข้าม", GEN_ROT),
r("36", "Pyridazine pyrazolecarboxamides (Dimpropyridaz)", "Chordotonal organ modulators – undefined target site",
  "รบกวนอวัยวะรับความรู้สึกแบบยืด ที่ตำแหน่งต่างจากกลุ่ม 9 และ 29 (ยังไม่ทราบโปรตีนเป้าหมาย)",
  "รบกวนการกินอาหารและพฤติกรรมอื่น", NERVE,
  "แหล่งไม่ได้ระบุว่าดื้อข้ามกับกลุ่ม 9 หรือ 29", GEN_ROT),
r("37", "Oxazosulfyl", "Vesicular acetylcholine transporter (VAChT) inhibitor",
  "จับตัวขนส่งอะเซทิลโคลีนเข้าถุงไซแนปส์ (VAChT)", "การส่งสัญญาณประสาทถูกปิดกั้น ระบบประสาทหยุดทำงานและเป็นอัมพาต", NERVE,
  "แหล่งไม่ได้ระบุกลุ่มที่ดื้อข้าม", GEN_ROT),
r("UN", "Azadirachtin; Benzoximate; Benzpyrimoxan; Bromopropylate; Chinomethionat; Dicofol; Lime sulfur; Mancozeb; Pyridalyl; Sulfur",
  "Compounds of unknown or uncertain MoA", "ยังไม่ทราบหรือไม่แน่ชัด", "", "",
  EXEMPT + "; IRAC หมายเหตุตาราง i: ไดโคฟอลและโบรโมโพรพิเลตดื้อข้ามกับอะบาเมกติน (กลุ่ม 6) ห้ามใช้ต่อกัน", EXEMPT,
  notes="แมนโคเซบ (FRAC M 03) กำมะถัน (FRAC M 02) และคิโนเมไทโอเนต (FRAC M 10) อยู่ทั้งในรายการ IRAC และ FRAC"),
r("UNB", "Burkholderia spp; Wolbachia pipientis (Zap)", "Bacterial agents (non-Bt) of unknown or uncertain MoA",
  "ยังไม่ทราบหรือไม่แน่ชัด", "", "", EXEMPT, EXEMPT),
r("UNE", "Botanical essences, extracts and unrefined oils (เช่น Neem oil)", "Botanical essence including synthetic, extracts and unrefined oils with unknown or uncertain MoA",
  "ยังไม่ทราบหรือไม่แน่ชัด", "", "", EXEMPT, EXEMPT),
r("UNF", "Beauveria bassiana strains; Metarhizium brunneum F52; Akanthomyces muscarius Ve6; Paecilomyces fumosoroseus Apopka 97", "Fungal agents of unknown or uncertain MoA",
  "ยังไม่ทราบหรือไม่แน่ชัด", "", "", EXEMPT, EXEMPT),
r("UNM", "Diatomaceous earth; Mineral oil; Polydimethylsiloxane (PDMS)", "Non-specific mechanical and physical disruptors",
  "รบกวนทางกลและทางกายภาพแบบไม่จำเพาะ", "", "", EXEMPT, EXEMPT),
r("UNP", "", "Peptides of unknown or uncertain MoA", "ยังไม่ทราบหรือไม่แน่ชัด", "", "", EXEMPT, EXEMPT,
  notes="ตาราง v11.5 ไม่มีรายชื่อสารในกลุ่มนี้"),
r("UNV", "", "Viral agents (non-baculovirus) of unknown or uncertain MoA", "ยังไม่ทราบหรือไม่แน่ชัด", "", "", EXEMPT, EXEMPT,
  notes="ตาราง v11.5 ไม่มีรายชื่อสารในกลุ่มนี้"),
]

# ---- additions from DOA 2566 (doa_safe_2566, pages 23-34: group MoA descriptions based on IRAC 2023) ----
DOA = "doa_safe_2566"
DOA_EFFECT = {
 "1": "ACh คั่งที่ปลายประสาท กระแสประสาทถ่ายทอดไม่หยุด (hyperexcitation) จนแมลงตาย",
 "2": "คลอไรด์ไอออนเข้าเซลล์ประสาทไม่ได้ ส่งกระแสประสาทมากผิดปกติ (hyperexcitation); ฟิโพรนิลขัดขวางช่องคลอไรด์ที่ทำงานโดยกลูตาเมตได้ด้วย",
 "3": "ช่องโซเดียมปิดช้ากว่าปกติ กระแสประสาทยาวนาน ออกฤทธิ์รวดเร็วมาก แมลงตายทันทีเมื่อได้รับสาร (knockdown)",
 "4": "ระยะแรกกระตุ้นการส่งกระแสประสาทมากผิดปกติ ระยะต่อมาตัวรับเปลี่ยนรูปจนทำงานไม่ได้ (desensitized); สารกลุ่มนี้มีพิษสูงมากต่อผึ้ง ไม่ควรใช้ช่วงพืชออกดอกและมีผึ้งช่วยผสมเกสร",
 "5": "กระตุ้น nAChR ให้ส่งกระแสประสาทมากผิดปกติ คล้ายกลุ่ม 4 แต่จับคนละตำแหน่ง",
 "6": "ยับยั้งการนำกระแสประสาทระหว่างเซลล์ประสาทกับกล้ามเนื้อ (hyperpolarization) กล้ามเนื้อแมลงเป็นอัมพาต",
 "7": "แมลงลอกคราบไม่สมบูรณ์ ตัวอ่อนผิดปกติ ไม่เจริญเป็นตัวเต็มวัย และมีผลฆ่าไข่ (ovicidal)",
 "9": "chordotonal organ ทำงานผิดปกติ แมลงมีพฤติกรรมการกินและพฤติกรรมอื่นผิดปกติ",
 "10": "ยับยั้งการสร้างไคตินของผนังลำตัวไร ฆ่าไข่และตัวอ่อนไรได้ดี แต่ไม่ฆ่าตัวเต็มวัยไร",
 "11": "ผลึกโปรตีนละลายในทางเดินอาหารที่เป็นด่าง ปล่อยสารพิษจับผนังลำไส้ส่วนกลาง เกิดรู แมลงป่วยและตายจากการติดเชื้อในกระแสโลหิต (ต้องกินเข้าไป)",
 "12": "เซลล์ของแมลงขาดพลังงาน",
 "13": "สังเคราะห์ ATP ไม่ได้ แมลงขาดพลังงานและตายในที่สุด",
 "14": "เป็น proinsecticide เปลี่ยนเป็นเนรีสท็อกซินในตัวแมลง ขวางช่องไอออนของ nAChR ส่งกระแสประสาทไม่ได้และเป็นอัมพาต",
 "15": "ใช้กับระยะหนอน ผนังลำตัวใหม่เปราะ ปริแตก แมลงตายขณะลอกคราบหรือพิการ; ออกฤทธิ์เฉพาะหนอนผีเสื้อและหนอนด้วง",
 "16": "ยับยั้งการสร้างไคตินเหมือนกลุ่ม 15 แต่ออกฤทธิ์เฉพาะแมลงปากดูดอันดับ Hemiptera (เพลี้ยอ่อน เพลี้ยแป้ง เพลี้ยหอย เพลี้ยจักจั่น เพลี้ยกระโดด แมลงหวี่ขาว)",
 "17": "หนอนแมลงวัน (Diptera) ลอกคราบตามปกติไม่ได้",
 "18": "สร้างผนังลำตัวใหม่ผิดปกติ ลอกคราบเก่าไม่ออก และตายในที่สุด; ออกฤทธิ์กับหนอนผีเสื้อและหนอนด้วง",
 "19": "ตื่นตัวสูงมาก (hyperexcitation) สั่น ควบคุมตัวเองไม่ได้ และกินอาหารไม่ได้",
 "20": "ยับยั้งการผลิต ATP แมลงตายจากการขาดพลังงาน",
 "21": "แมลงและไรเป็นอัมพาตและตายจากการขาดพลังงาน ฤทธิ์กว้างทั้งแมลงปากกัดและปากดูด",
 "22": "ไม่เกิดการถ่ายทอดกระแสประสาท แมลงเป็นอัมพาต",
 "23": "สังเคราะห์กรดไขมันไม่ได้ ตัวอ่อนหยุดการเจริญเติบโต",
 "24": "ยับยั้งการผลิต ATP แมลงตายจากการขาดพลังงาน",
 "25": "ยับยั้งการผลิต ATP แมลงตายจากการขาดพลังงาน",
 "28": "กล้ามเนื้อหดตัวตลอดเวลา ปากกัดกินใบไม่ได้ เดินหรือเคลื่อนไหวไม่ได้ และเป็นอัมพาต",
 "29": "chordotonal organ ทำงานผิดปกติ แมลงมีพฤติกรรมการกินและพฤติกรรมอื่นผิดปกติ",
 "30": "การส่งกระแสประสาทผิดปกติ",
 "33": "การส่งกระแสประสาทผิดปกติ",
 "34": "ยับยั้งการผลิต ATP แมลงตายจากการขาดพลังงาน",
 "36": "chordotonal organ ทำงานผิดปกติ แมลงมีพฤติกรรมการกินและพฤติกรรมอื่นผิดปกติ",
}
DOA_SPEED = {
 "3": "กรมวิชาการเกษตร 2566: ออกฤทธิ์รวดเร็วมาก แมลงตายทันที (knockdown)",
 "21": "กรมวิชาการเกษตร 2566: ออกฤทธิ์เร็ว",
}
for row in IRAC_ROWS:
    c = row["group_code"]
    if c in DOA_EFFECT:
        e = row["effect_on_pest"]
        row["effect_on_pest"] = (("IRAC: " + e + "; ") if e else "") + "กรมวิชาการเกษตร 2566: " + DOA_EFFECT[c]
        if DOA not in row["source_ids"]:
            row["source_ids"] += ";" + DOA
    elif row["effect_on_pest"]:
        row["effect_on_pest"] = "IRAC: " + row["effect_on_pest"]
    if c in DOA_SPEED:
        row["speed_of_action"] += "; " + DOA_SPEED[c]
    if c == "UN":
        row["notes"] += "; กรมวิชาการเกษตร 2566 (อิง IRAC 2023) ยังจัด oxazosulfyl ไว้ใน UN แต่ IRAC v11.5 ย้ายไปกลุ่ม 37 ให้ใช้ตาม v11.5"
    if c == "37":
        row["notes"] = "IRAC v11.5 จัดเป็นกลุ่มใหม่ ส่วนกรมวิชาการเกษตร 2566 (อิง IRAC 2023) ยังจัดไว้ใน UN ให้ใช้ตาม v11.5"
