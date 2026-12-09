# -*- coding: utf-8 -*-
# FRAC rows. Source: FRAC Code List 2026 (last update May 2026) + FRAC web pages (accessed 2026-12-09)
# + DOA documents. Transcribed/translated by durian-expert.

FR = "frac_code_list_2026"
OK = "ยืนยันจากแหล่งที่เปิดอ่าน"
CONFLICT = "แหล่งข้อมูลขัดแย้งกัน"
RMR = "FRAC 2026: ต้องมีการจัดการความต้านทาน (Resistance Management required)"
SEE_ALL = "ไม่มีกติกาเฉพาะกลุ่มนี้ในแหล่งที่ตรวจ ใช้กติกาทั่วไปในแถว FRAC ALL"
XR_GENERIC = "FRAC 2026 (บทนำ): ถ้าพบการดื้อในสารตัวหนึ่งของกลุ่ม มีแนวโน้มสูง (แต่ไม่เสมอไป) ว่าจะดื้อข้ามกับสารอื่นในกลุ่มเดียวกัน"

def f(code, sub, name, target, risk, cross="", rot="", limits=SEE_ALL, effect="", src=FR, status=OK, notes=""):
    return dict(moa_system="FRAC", group_code=code, subgroup=sub, group_name=name,
                target_site=target, effect_on_pest=effect, speed_of_action="",
                resistance_risk=risk, cross_resistance_groups=cross or XR_GENERIC,
                rotation_guidance=rot, max_applications_or_limits=limits,
                source_ids=src, verification_status=status, notes=notes)

M_RISK = "ต่ำ: FRAC 2026 ถือว่ากลุ่ม M เป็นกลุ่มเสี่ยงต่ำ ไม่มีสัญญาณการดื้อ (generally considered as a low risk group without any signs of resistance developing)"
M_TGT = "ออกฤทธิ์หลายตำแหน่งแบบสัมผัส (multi-site contact activity)"
M_NOTE = "แหล่งไม่ได้เขียนว่ากลุ่ม M ยกเว้นจากกติกาการสลับ"
P_RISK = "ไม่ทราบการดื้อ (resistance not known)"
P_TGT = "ชักนำให้พืชสร้างภูมิต้านทาน (host plant defence induction)"

FRAC_ROWS = [
f("ALL", "", "กติกาทั่วไปของ FRAC และกรมวิชาการเกษตร (ใช้กับทุกกลุ่มสารป้องกันกำจัดโรคพืช)",
  "", "FRAC 2026: ความเสี่ยงโดยกำเนิดของแต่ละกลุ่มแบ่งเป็นต่ำ ปานกลาง สูง ตาม FRAC Monograph 1-3 การจัดการความต้านทานขึ้นกับความเสี่ยงของสาร ของเชื้อ และของสภาพการปลูก",
  XR_GENERIC + "; ระดับการดื้อข้ามอาจต่างกันระหว่างสารในกลุ่มและระหว่างชนิดเชื้อ; รหัส FRAC จัดตามรูปแบบการดื้อข้าม ให้ใช้รหัสนี้บนฉลาก",
  "กรมวิชาการเกษตร 2562 (โรคทุเรียน หน้า 42): หลีกเลี่ยงการใช้สารกลุ่มเดียวกันหรือประเภทเดียวกันติดต่อกันเป็นเวลานาน โดยเฉพาะสารดูดซึม ไม่ใช้สารเกินความจำเป็น ใช้วิธีอื่นผสมผสาน "
  "และไม่ผสมสารที่มีรหัส FRAC เดียวกันรวมกัน เพราะเชื้ออาจดื้อได้ทั้งกลุ่ม; กรมวิชาการเกษตร 2562 หน้า 43: อัตราและจำนวนครั้งให้เป็นไปตามฉลาก ไม่ผสมสารหลายชนิดเองโดยไม่มีคำแนะนำ "
  "ห้ามผสมสารที่ควรพ่นเดี่ยว เช่น ฮอร์โมน ชีวภัณฑ์ และสารปฏิชีวนะ กับสารป้องกันกำจัดศัตรูพืช; "
  "กรมวิชาการเกษตร 2562 (หน้า PDF 22 เรื่องรากเน่าโคนเน่า): การพ่นหรือราดดินด้วยสารป้องกันกำจัดโรคพืชทุก 6 เดือนหรือ 1 ปีเพื่อป้องกันโรคในต้นปกติ สิ้นเปลือง และเชื้อในดินที่สัมผัสสารบ่อยมีโอกาสพัฒนาสายพันธุ์ที่ดื้อ",
  "ไม่มีจำนวนครั้งสูงสุดทั่วไป FRAC กำหนดเฉพาะกลุ่มและเฉพาะพืช (ไม่มีหน้าคำแนะนำสำหรับทุเรียน)",
  src=FR + ";doa_disease_2562",
  notes="FRAC 2026: ขอข้อมูลการดื้อล่าสุดรายเชื้อและรายสารจากผู้แทน FRAC ในพื้นที่ ผู้ผลิต หรือนักวิชาการ; รายชื่อในตารางไม่ได้หมายความว่าขึ้นทะเบียนในประเทศใด"),

# A nucleic acids
f("4", "A1", "PA-fungicides (PhenylAmides): acylalanines, oxazolidinones, butyrolactones",
  "RNA polymerase I (การสังเคราะห์กรดนิวคลีอิก)",
  "สูง (High Risk) FRAC 2026; กรมวิชาการเกษตร 2562: ความเสี่ยงสูง โดยเฉพาะเชื้อรา Phytophthora",
  "FRAC 2026: การดื้อและการดื้อข้ามรู้จักกันดีในเชื้อโอโอไมซีตหลายชนิด แต่ยังไม่ทราบกลไก; สารในกลุ่ม: benalaxyl, benalaxyl-M, furalaxyl, metalaxyl, metalaxyl-M (mefenoxam), oxadixyl, ofurace",
  "FRAC (หน้า Phenylamides): ใช้แบบป้องกัน ไม่ใช้แบบรักษาหรือกำจัด; การพ่นทางใบให้ใช้สูตรผสมสำเร็จที่มีสารคู่ผสมต่างกลุ่มที่ได้ผล; ไม่ใช้ราดดินเพื่อคุมโรคทางใบ; "
  "กรมวิชาการเกษตร (สวพ.6 2565 อ้างคำแนะนำปี 2560): โรครากเน่าโคนเน่าระยะเริ่มต้น พ่นฟอสอีทิล-อะลูมิเนียมทุก 7 วัน ใช้สลับกับเมทาแลกซิล (สลับกลุ่ม P 07 กับ 4)",
  "FRAC (หน้า Phenylamides ปรับปรุงมีนาคม 2563): 2-4 ครั้งต่อพืชต่อปี ติดต่อกันไม่เกิน 2 ครั้ง ช่วงห่างไม่เกิน 14 วัน (สั้นลงได้เมื่อโรครุนแรง)",
  effect="กรมวิชาการเกษตร 2562: รบกวนการสังเคราะห์กรดนิวคลีอิก",
  src=FR + ";frac_web_pa_2026;doa_disease_2562;doa_oard6_rootrot_2565",
  notes="สวพ.6 2565 (หัวข้อการจัดการป้องกันกำจัดเชื้อที่ลำต้น กิ่ง และใบ) แนะนำพ่นสลับ เมทาแลกซิล ฟอสฟอรัสแอซิด ฟอสอีทิล-อะลูมิเนียม โอฟูเรซ ทุก 10 วัน [อนุมาน] เมทาแลกซิลกับโอฟูเรซเป็น FRAC 4 ทั้งคู่ ฟอสฟอรัสแอซิดกับฟอสอีทิล-อะลูมิเนียมเป็น P 07 ทั้งคู่ การเปลี่ยนภายในคู่นี้ไม่ใช่การสลับกลุ่ม; "
        "FRAC ไม่ได้ทำคำแนะนำเฉพาะทุเรียน จำนวนครั้งข้างต้นเป็นคำแนะนำทั่วไปของ FRAC"),
f("8", "A2", "hydroxy-(2-amino-)pyrimidines", "adenosine deaminase", "ปานกลาง (Medium Risk)",
  "FRAC 2026: การดื้อและการดื้อข้ามพบในราแป้ง; สาร: bupirimate, dimethirimol, ethirimol", RMR),
f("32", "A3", "heteroaromatics: isoxazoles, isothiazolones, imino-tosyl pyrimidinone", "การสังเคราะห์ DNA/RNA (เสนอ)", "ไม่ทราบการดื้อ (resistance not known)",
  "", "", notes="สาร: hymexazole, octhilinone, flumetylsulforim"),
f("31", "A4", "carboxylic acids", "DNA topoisomerase type II (gyrase)", "สารฆ่าแบคทีเรีย มีการดื้อแล้ว ความเสี่ยงในเชื้อราไม่ทราบ",
  "", RMR, notes="สาร: oxolinic acid"),
f("52", "A5", "DHODHI-fungicides", "dihydroorotate dehydrogenase ในการสังเคราะห์ไพริมิดีน", "ปานกลางถึงสูง (Medium to High Risk)",
  "", RMR, notes="สาร: ipflufenoquin, quinofumelin, feneptamidoquin"),
f("56", "A6", "HDAC inhibitors (oxadiazol benzamides)", "class II histone deacetylase", "ไม่ทราบการดื้อ ความเสี่ยงปานกลาง (Medium Risk)",
  "", RMR, notes="สาร: flufenoxadiazam"),

# B cytoskeleton
f("1", "B1", "MBC-fungicides (Methyl Benzimidazole Carbamates): benzimidazoles, thiophanates",
  "การรวมตัวของทูบูลิน (tubulin polymerization) โครงร่างเซลล์",
  "สูง (High Risk) FRAC 2026; กรมวิชาการเกษตร 2562: ความเสี่ยงสูง",
  "FRAC 2026: พบการดื้อทั่วไปในเชื้อราหลายชนิด (กลายพันธุ์ที่ยีน β-tubulin ส่วนใหญ่ E198A/G/K, F200Y) ดื้อข้ามในทางบวกระหว่างสารในกลุ่ม และดื้อข้ามในทางลบกับ N-phenyl carbamates (กลุ่ม 10); "
  "สาร: benomyl, carbendazim, fuberidazole, thiabendazole, thiophanate, thiophanate-methyl",
  "FRAC (หน้า Benzimidazoles): ใช้ได้ทั้งแบบผสมและแบบสลับ ถ้าผสมในถังต้องใช้อัตราตามฉลากร่วมกับสารคู่ผสมที่ได้ผลและไม่ดื้อข้าม ต้องอยู่ในโปรแกรมพ่น ห้ามใช้กลุ่มนี้อย่างเดียว "
  "การใช้แบบรักษาหลังเชื้อเข้าแล้วให้สงวนไว้เฉพาะกรณีไม่มีทางเลือกอื่น",
  "FRAC (หน้า Benzimidazoles): จำนวนครั้งรวมไม่เกินที่ฉลากระบุ",
  effect="กรมวิชาการเกษตร 2562: รบกวนการขยายพันธุ์และการแบ่งเซลล์",
  src=FR + ";frac_web_mbc_2026;doa_disease_2562",
  notes="ไทโอฟาเนต-เมทิล อยู่กลุ่มเดียวกับคาร์เบนดาซิมและเบโนมิล"),
f("10", "B2", "N-phenyl carbamates", "การรวมตัวของทูบูลิน", "สูง (High Risk)",
  "FRAC 2026: พบการดื้อ (กลายพันธุ์ E198K) ดื้อข้ามในทางลบกับ benzimidazoles (กลุ่ม 1); สาร: diethofencarb", RMR),
f("22", "B3", "benzamides (toluamides), thiazole carboxamide", "การรวมตัวของทูบูลิน", "ต่ำถึงปานกลาง (Low to Medium Risk)",
  "", RMR, notes="สาร: zoxamide, ethaboxam"),
f("20", "B4", "phenylureas", "การแบ่งเซลล์ (ไม่ทราบตำแหน่ง)", "ไม่ทราบการดื้อ (resistance not known)",
  "", "", notes="สาร: pencycuron"),
f("43", "B5", "benzamides (pyridinylmethyl-benzamides)", "การย้ายตำแหน่งของโปรตีนคล้าย spectrin", "ปานกลาง (Medium Risk)",
  "FRAC 2026: พบเชื้อดื้อในราน้ำค้างองุ่น; สาร: fluopicolide, fluopimomide", RMR),
f("47", "B6", "cyanoacrylates (aminocyanoacrylates)", "การทำงานของ actin/myosin/fimbrin", "ปานกลางถึงสูง (Medium to High Risk)",
  "FRAC 2026: พบการดื้อใน Fusarium graminearum; สาร: phenamacril", RMR),
f("50", "B6", "aryl-phenyl-ketones (benzophenone, benzoylpyridine)", "การทำงานของ actin/myosin/fimbrin", "ปานกลาง (Medium Risk)",
  "FRAC 2026: พบเชื้อที่ไวลดลงในราแป้ง (Blumeria, Sphaerotheca); สาร: metrafenone, pyriofenone", RMR,
  notes="จัดใหม่จาก U8 ในปี 2561 (2018)"),
f("53", "B7", "pyridazine", "ตัวปรับพลวัตของทูบูลิน", "สูง (High risk)", "", "", notes="สาร: pyridachlometyl"),

# C respiration
f("39", "C1", "complex I NADH oxido-reductase inhibitors: pyrimidinamines, pyrazole-MET1, quinazoline",
  "การหายใจ: complex I (NADH oxido-reductase)", "ไม่ทราบการดื้อ (resistance not known)",
  "", "", notes="สาร: diflumetorim, tolfenpyrad, fenpyroximate, fenazaquin ซึ่ง 3 ตัวหลังอยู่ใน IRAC 21A ด้วย"),
f("7", "C2", "SDHI-fungicides (Succinate dehydrogenase inhibitors)",
  "การหายใจ: complex II (succinate dehydrogenase)",
  "ปานกลางถึงสูง (Medium to High Risk) FRAC 2026; กรมวิชาการเกษตร 2562: ความเสี่ยงปานกลาง-สูง",
  "FRAC 2026: พบการดื้อในเชื้อหลายชนิดทั้งในแปลงและในห้องปฏิบัติการ กลายพันธุ์ที่ยีน sdh; FRAC (หน้า SDHI): สาร SDHI ดื้อข้ามกัน การจัดการต้องเหมือนกันทุกตัว "
  "สาร SDHI ผสมกันเองไม่ถือเป็นการต้านการดื้อ ให้นับเป็น SDHI เดี่ยว; สารในกลุ่มรวม: boscalid, fluopyram, fluxapyroxad, penthiopyrad, flutolanil, thifluzamide, carboxin, pydiflumetofen ฯลฯ",
  "FRAC (หน้า SDHI ปรับปรุงมีนาคม 2565): ต้องจำกัดจำนวนครั้งในโปรแกรม ใช้อัตราและช่วงห่างตามผู้ผลิต สารคู่ผสมต้องต่างกลุ่ม ใช้แบบป้องกันหรือตอนโรคเริ่มต้น; "
  "ตัวอย่างพืช: องุ่น ถ้าใช้เดี่ยวต้องสลับอย่างเคร่งครัดกับกลุ่มอื่น ถ้าใช้แบบผสมติดกันได้ไม่เกิน 2 ครั้ง",
  "FRAC (หน้า SDHI) เฉพาะพืช ไม่มีทุเรียน: องุ่นและไม้ผลมีเมล็ดแข็ง (stone fruit) สูงสุด 3 ครั้งต่อปี และองุ่นไม่เกิน 50% ของจำนวนพ่นทั้งหมด (4 ครั้งถ้าพ่นรวม 12 ครั้งขึ้นไป); ธัญพืช ถั่วเหลือง 2 ครั้งต่อรอบปลูก; ฝ้าย 3 ครั้ง ติดกันไม่เกิน 2",
  effect="กรมวิชาการเกษตร 2562: รบกวนขบวนการหายใจ",
  src=FR + ";frac_web_sdhi_2026;doa_disease_2562",
  notes="ตัวเลขจำนวนครั้งของ FRAC เป็นของพืชอื่น ห้ามนำไปใช้กับทุเรียนโดยตรง ให้ยึดฉลาก; [อนุมาน] IRAC กลุ่ม 25 ออกฤทธิ์ที่ complex II เช่นกัน แหล่งไม่ได้ระบุการดื้อข้ามระหว่างระบบ"),
f("11", "C3", "QoI-fungicides (Quinone outside Inhibitors)",
  "การหายใจ: complex III cytochrome bc1 ตำแหน่ง Qo (ยีน cyt b)",
  "สูง (High Risk) FRAC 2026; กรมวิชาการเกษตร 2562: ความเสี่ยงสูง",
  "FRAC 2026: พบการดื้อในเชื้อหลายชนิด (กลายพันธุ์ G143A, F129L และกลไกอื่น) ดื้อข้ามกันทุกตัวในรหัส 11 สำหรับเชื้อที่มี G143A; รหัส 11A (metyltetraprole) ไม่ดื้อข้ามกับรหัส 11 ในเชื้อ G143A; "
  "สารในกลุ่มรวม: azoxystrobin, pyraclostrobin, trifloxystrobin, kresoxim-methyl, picoxystrobin, famoxadone, fenamidone, fluoxastrobin ฯลฯ",
  "FRAC (หน้า QoI ทบทวนมกราคม 2567): ต้องจำกัดจำนวนครั้งในโปรแกรม; สาร QoI เดี่ยวใช้ครั้งเดียวหรือเป็นช่วงสลับกับกลุ่มที่ไม่ดื้อข้าม; เลือกสารคู่ผสมที่คุมเชื้อเป้าหมายได้จริง; "
  "สารผสมที่มีแต่ QoI ไม่ถือเป็นการต้านการดื้อ; ใช้ระยะแรกของโรค (แบบป้องกัน); ธัญพืช: อย่าพึ่งฤทธิ์รักษาของ QoI อย่างเดียว",
  "FRAC (หน้า QoI): จำนวนครั้งสูงสุดกำหนดรายพืช ไม่มีทุเรียน; ตัวอย่าง: องุ่นสูงสุด 4 ครั้งและไม่เกิน 33% ของจำนวนพ่นทั้งหมด; ไม้ผลมีแกน (pome fruit) สูงสุด 3 ครั้ง (4 ครั้งถ้าพ่นรวม 12 ครั้งขึ้นไป) และต้องใช้แบบผสมเท่านั้น; ถ้าใช้ทั้ง 11 และ 11A เพิ่มจำนวนครั้งสูงสุดได้ 1 ครั้ง",
  effect="FRAC (หน้า QoI): ยับยั้งการงอกของสปอร์ได้ดีมาก; กรมวิชาการเกษตร 2562: รบกวนขบวนการหายใจ",
  src=FR + ";frac_web_qoi_2026;doa_disease_2562",
  notes="ตัวเลขจำนวนครั้งของ FRAC เป็นของพืชอื่น ห้ามนำไปใช้กับทุเรียนโดยตรง ให้ยึดฉลาก; [อนุมาน] IRAC กลุ่ม 20 ออกฤทธิ์ที่ Qo เช่นกัน แหล่งไม่ได้ระบุการดื้อข้ามระหว่างระบบ"),
f("11A", "C3", "QoI-fungicides Subgroup A (tetrazolinones)",
  "การหายใจ: complex III ตำแหน่ง Qo", "สูง (High Risk)",
  "FRAC 2026: ยังไม่ทราบการดื้อ ไม่ดื้อข้ามกับรหัส 11 ในเชื้อที่มี G143A; สาร: metyltetraprole",
  "ดูแถว FRAC 11 (FRAC ให้ดูคำแนะนำ QoI เดียวกัน)",
  "FRAC (หน้า QoI): ถ้าใช้ทั้ง 11 และ 11A เพิ่มจำนวนครั้งสูงสุดของสารที่มี QoI ได้ 1 ครั้ง",
  src=FR + ";frac_web_qoi_2026"),
f("21", "C4", "QiI-fungicides (Quinone inside Inhibitors): cyano-imidazole, sulfamoyl-triazole, picolinamides",
  "การหายใจ: complex III cytochrome bc1 ตำแหน่ง Qi",
  "ไม่ทราบ แต่คาดว่าปานกลางถึงสูง (พบการกลายพันธุ์ที่ตำแหน่งเป้าหมายในสิ่งมีชีวิตต้นแบบ)",
  "FRAC 2026: ช่วงเชื้อที่ออกฤทธิ์ไม่ซ้อนกับสารสำหรับโอโอไมซีต cyazofamid และ amisulbrom; สาร: cyazofamid, amisulbrom, fenpicoxamid, florylpicoxamid, metarylpicoxamid", RMR),
f("29", "C5", "uncouplers of oxidative phosphorylation: dinitrophenyl-crotonates, 2,6-dinitro-anilines",
  "ตัดการเชื่อมโยงการสร้าง ATP (uncoupler)",
  "dinitrophenyl-crotonates: ไม่ทราบการดื้อ (มีฤทธิ์ฆ่าไรด้วย); fluazinam: ต่ำ (Low Risk) แต่มีรายงานการดื้อใน Botrytis ที่ญี่ปุ่น",
  "", "", notes="สาร: binapacryl, meptyldinocap, dinocap, fluazinam; ferimzone ย้ายไป U 14 ในปี 2555 (2012)"),
f("30", "C6", "organo tin compounds", "ยับยั้ง ATP synthase", "ต่ำถึงปานกลาง (Low to Medium Risk)",
  "FRAC 2026: มีรายงานการดื้อบางกรณี; สาร: fentin acetate, fentin chloride, fentin hydroxide", ""),
f("38", "C7", "thiophene-carboxamides", "การขนส่ง ATP (เสนอ)", "ต่ำ (Low Risk)", "FRAC 2026: มีรายงานการดื้อ; สาร: silthiofam", ""),
f("45", "C8", "QioSI fungicide (Quinone inside and outside inhibitor, stigmatellin binding mode; triazolo-pyrimidylamine)", "การหายใจ: complex III ทั้ง Qi และ Qo (แบบ stigmatellin)",
  "คาดว่าปานกลางถึงสูง (ยับยั้งตำแหน่งเดียว)", "FRAC 2026: ไม่ดื้อข้ามกับ QoI (กลุ่ม 11); สาร: ametoctradin", RMR),

# D amino acids / protein
f("9", "D1", "AP-fungicides (Anilino-Pyrimidines)", "การสังเคราะห์เมไทโอนีน (เสนอ)", "ปานกลาง (Medium Risk)",
  "FRAC 2026: พบการดื้อใน Botrytis และ Venturia พบประปรายใน Oculimacula; สาร: cyprodinil, mepanipyrim, pyrimethanil",
  "FRAC 2026: ดูคำแนะนำ AP ของ FRAC (ไม่ได้เปิดอ่านในรอบนี้)"),
f("23", "D2", "enopyranuronic acid antibiotic", "การสังเคราะห์โปรตีน (ไรโบโซม ขั้นสิ้นสุด)", "ต่ำถึงปานกลาง (Low to Medium Risk)",
  "", RMR, notes="สาร: blasticidin-S"),
f("24", "D3", "hexopyranosyl antibiotic", "การสังเคราะห์โปรตีน (ไรโบโซม ขั้นเริ่มต้น)", "ปานกลาง (Medium Risk)",
  "FRAC 2026: พบการดื้อในเชื้อราและแบคทีเรีย (P. glumae); สาร: kasugamycin", RMR),
f("25", "D4", "glucopyranosyl antibiotic", "การสังเคราะห์โปรตีน (ไรโบโซม ขั้นเริ่มต้น)", "สูง (High Risk)",
  "FRAC 2026: สารฆ่าแบคทีเรีย พบการดื้อแล้ว; สาร: streptomycin", RMR),
f("41", "D5", "tetracycline antibiotic", "การสังเคราะห์โปรตีน (ไรโบโซม ขั้นต่อสาย)", "สูง (High Risk)",
  "FRAC 2026: สารฆ่าแบคทีเรีย พบการดื้อแล้ว; สาร: oxytetracycline", RMR),
f("54", "D6", "benzoxaboroles", "leucyl-tRNA synthetase", "ต่ำ เพราะใช้หลังเก็บเกี่ยวเท่านั้น", "", "", notes="สาร: tavaborole"),

# E signal transduction
f("13", "E1", "aza-naphthalenes (aryloxyquinoline, quinazolinone)", "การส่งสัญญาณภายในเซลล์ (ไม่ทราบกลไก)", "ปานกลาง (Medium Risk)",
  "FRAC 2026: พบการดื้อต่อ quinoxyfen ดื้อข้ามใน Erysiphe necator แต่ไม่พบใน Blumeria graminis; สาร: quinoxyfen, proquinazid", RMR),
f("12", "E2", "PP-fungicides (PhenylPyrroles)", "MAP/Histidine kinase ในการส่งสัญญาณออสโมติก (os-2, HOG1)", "ต่ำถึงปานกลาง (Low to Medium Risk)",
  "FRAC 2026: พบการดื้อประปราย กลไกยังเป็นการคาดเดา; สาร: fenpiclonil, fludioxonil", RMR),
f("2", "E3", "dicarboximides", "MAP/Histidine kinase ในการส่งสัญญาณออสโมติก (os-1, Daf1)", "ปานกลางถึงสูง (Medium to High Risk)",
  "FRAC 2026: พบการดื้อทั่วไปใน Botrytis และเชื้ออื่น (กลายพันธุ์ OS-1 ส่วนใหญ่ I365S) ดื้อข้ามกันทั่วไปในกลุ่ม; สาร: chlozolinate, dimethachlone, iprodione, procymidone, vinclozolin",
  "FRAC 2026: ดูคำแนะนำ Dicarboximide ของ FRAC (ไม่ได้เปิดอ่านในรอบนี้)"),

# F lipids / membranes
f("6", "F2", "phosphoro-thiolates, dithiolanes", "การสังเคราะห์ฟอสโฟลิพิด (methyltransferase)",
  "ต่ำถึงปานกลาง (Low to Medium Risk) FRAC 2026; กรมวิชาการเกษตร 2562: ความเสี่ยงต่ำ-ปานกลาง",
  "FRAC 2026: พบการดื้อในเชื้อบางชนิด; สาร: edifenphos, iprobenfos (IBP), pyrazophos, isoprothiolane",
  "FRAC 2026: ต้องมีการจัดการความต้านทานถ้าใช้กับเชื้อที่มีความเสี่ยง",
  effect="กรมวิชาการเกษตร 2562 เขียนว่า 'รบกวนสังเคราะห์หรือขนส่งโปรตีน หรือการทำงานของผนังเซลล์'",
  src=FR + ";doa_disease_2562", status=CONFLICT,
  notes="ขัดกันเรื่องเป้าหมาย: FRAC 2026 ระบุการสังเคราะห์ฟอสโฟลิพิด (methyltransferase) แต่ตารางกรมวิชาการเกษตร 2562 (อ้าง FRAC 2019) เขียนว่ารบกวนการสังเคราะห์หรือขนส่งโปรตีนหรือผนังเซลล์ ให้ใช้ตาม FRAC 2026"),
f("14", "F3", "AH-fungicides (Aromatic Hydrocarbons), heteroaromatics (1,2,4-thiadiazoles)", "การเกิดเปอร์ออกซิเดชันในเซลล์ (เสนอ)", "ต่ำถึงปานกลาง (Low to Medium Risk)",
  "FRAC 2026: พบการดื้อในเชื้อบางชนิด รูปแบบการดื้อข้ามซับซ้อนเพราะช่วงเชื้อที่ออกฤทธิ์ต่างกัน; สาร: biphenyl, chloroneb, dicloran, quintozene, tecnazene, tolclofos-methyl, etridiazole", ""),
f("28", "F4", "carbamates", "การซึมผ่านของเยื่อหุ้มเซลล์ กรดไขมัน (เสนอ)", "ต่ำถึงปานกลาง (Low to Medium Risk)",
  "", RMR, notes="สาร: iodocarb, propamocarb, prothiocarb"),
f("48", "F8", "Polyene (amphoteric macrolide antifungal antibiotic)", "จับเออร์โกสเตอรอล", "ไม่ทราบการดื้อ (resistance not known)",
  "", "", notes="สาร: natamycin (pimaricin)"),
f("49", "F9", "OSBPI-fungicides (oxysterol binding protein homologue inhibition)", "สมดุลและการขนส่ง/เก็บไขมัน", "คาดว่าปานกลางถึงสูง (ยับยั้งตำแหน่งเดียว)",
  "", RMR, notes="สาร: oxathiapiprolin, fluoxapiprolin; เดิมคือ U15"),
f("51", "F10", "protein fragment (polypeptide)", "ทำปฏิกิริยากับส่วนไขมันของเยื่อหุ้มเซลล์ มีผลหลายอย่างต่อความสมบูรณ์ของเยื่อหุ้ม", "ไม่ทราบการดื้อ (resistance not known)",
  "", "", notes="สาร: ASFBIOF01-02"),

# G sterol
f("3", "G1", "DMI-fungicides (DeMethylation Inhibitors) (SBI: Class I): piperazines, pyridines, pyrimidines, imidazoles, triazoles, triazolinthiones",
  "เอนไซม์ C14-demethylase ในการสังเคราะห์สเตอรอลของเยื่อหุ้มเซลล์ (erg11/cyp51)",
  "ปานกลาง (Medium risk) FRAC 2026; กรมวิชาการเกษตร 2562: ความเสี่ยงปานกลาง",
  "FRAC 2026: ควรถือว่ามีการดื้อข้ามระหว่างสาร DMI ที่ออกฤทธิ์ต่อเชื้อชนิดเดียวกัน; DMI ไม่ดื้อข้ามกับ SBI กลุ่มอื่น (5, 17, 18); สาร DMI แต่ละตัวมีช่วงเชื้อที่ออกฤทธิ์ต่างกันมาก; "
  "สารในกลุ่มรวม: prochloraz, imazalil, hexaconazole, tebuconazole, flutriafol, difenoconazole, propiconazole, prothioconazole ฯลฯ",
  "FRAC (หน้า SBI): ไม่ใช้ SBI อย่างเดียวซ้ำในพืชเดียวกันในฤดูเดียว (กรณีเชื้อเสี่ยงสูง โรครุนแรง) แนะนำสลับเป็นช่วงหรือสลับครั้งต่อครั้ง หรือผสมกับสารที่ได้ผลและไม่ดื้อข้าม "
  "ถ้ามีทางเลือกน้อย ให้สงวน SBI ไว้ใช้ช่วงวิกฤตของฤดูหรือระยะพืช ใช้อัตราตามผู้ผลิต; ธัญพืช: ห้ามแบ่งพ่นอัตราต่ำหลายครั้ง หลีกเลี่ยงการใช้แบบรักษา; แอปเปิล: ใช้แบบป้องกันเป็นอันดับแรก",
  "FRAC (หน้า SBI) เฉพาะพืช ไม่มีทุเรียน: องุ่น (ราแป้ง) สูงสุด 4 ครั้งต่อฤดูต่อกลไก; แอปเปิล (ราตกสะเก็ด) DMI สูงสุด 4 ครั้งทั้งเดี่ยวและผสม",
  effect="กรมวิชาการเกษตร 2562 เขียนว่า 'รบกวนการสังเคราะห์สเตอโรลในผนังเซลล์' (FRAC ระบุว่าสเตอรอลอยู่ในเยื่อหุ้มเซลล์ ไม่ใช่ผนังเซลล์)",
  src=FR + ";frac_web_sbi_2026;doa_disease_2562",
  notes="ตัวเลขจำนวนครั้งของ FRAC เป็นของพืชอื่น ห้ามนำไปใช้กับทุเรียนโดยตรง ให้ยึดฉลาก"),
f("5", "G2", "Amines (\"morpholines\") (SBI: Class II): morpholines, piperidines, spiroketal-amines",
  "Δ14-reductase และ Δ8→Δ7-isomerase ในการสังเคราะห์สเตอรอล (erg24, erg2)", "ต่ำถึงปานกลาง (Low to Medium Risk)",
  "FRAC 2026: ความไวลดลงในราแป้ง ดื้อข้ามภายในกลุ่มโดยทั่วไป แต่ไม่ดื้อข้ามกับ SBI กลุ่มอื่น; สาร: aldimorph, dodemorph, fenpropimorph, tridemorph, fenpropidin, piperalin, spiroxamine",
  "FRAC (หน้า SBI): เหมือนกติกาทั่วไปของ SBI ในแถว FRAC 3", "FRAC (หน้า SBI) องุ่น (ราแป้ง): สูงสุด 4 ครั้งต่อฤดูต่อกลไก (พืชอื่น ไม่ใช่ทุเรียน)",
  src=FR + ";frac_web_sbi_2026"),
f("17", "G3", "KRI-fungicides (KetoReductase Inhibitors) (SBI: Class III)", "3-keto reductase, C4-demethylation (erg27)", "ต่ำถึงปานกลาง (Low to Medium Risk)",
  "FRAC (หน้า SBI): ไม่ดื้อข้ามระหว่าง SBI ต่างกลุ่ม; สาร: fenhexamid, fenpyrazamine",
  RMR + "; FRAC (หน้า SBI) ราสีเทา Botrytis ในองุ่น สตรอว์เบอร์รี ราสเบอร์รี: ใช้แบบป้องกันเท่านั้น สลับครั้งต่อครั้งอย่างเคร่งครัด ห้ามพ่นเป็นช่วงติดกัน",
  "FRAC (หน้า SBI): ไม่เกิน 50% ของการพ่นคุม Botrytis ทั้งหมด (องุ่น สตรอว์เบอร์รี ราสเบอร์รี)",
  src=FR + ";frac_web_sbi_2026"),
f("18", "G4", "SBI class IV: thiocarbamates, allylamines", "squalene epoxidase ในการสังเคราะห์สเตอรอล (erg1)", "ไม่ทราบการดื้อ (resistance not known)",
  "", "", notes="สาร: pyributicarb (มีฤทธิ์กำจัดวัชพืชด้วย); naftifine, terbinafine ใช้ทางการแพทย์เท่านั้น"),

# H cell wall
f("19", "H4", "polyoxins (peptidyl pyrimidine nucleoside)", "chitin synthase (การสร้างผนังเซลล์)", "ปานกลาง (Medium Risk)",
  "FRAC 2026: พบการดื้อแล้ว; สาร: polyoxin", RMR),
f("40", "H5", "CAA-fungicides (Carboxylic Acid Amides): cinnamic acid amides, valinamide carbamates, mandelic acid amides",
  "cellulose synthase (การสร้างผนังเซลล์)", "ต่ำถึงปานกลาง (Low to Medium Risk)",
  "FRAC 2026: ดื้อข้ามกันทุกตัวในกลุ่ม CAA; พบการดื้อใน Plasmopara viticola แต่ไม่พบใน Phytophthora infestans; สาร: dimethomorph, flumorph, pyrimorph, benthiavalicarb, iprovalicarb, valifenalate, mandipropamid",
  "FRAC (หน้า CAA ทบทวนมกราคม 2567): ใช้แบบป้องกันเป็นหลัก แนะนำสลับกับสารกลไกอื่นในโปรแกรมพ่น ดูรายละเอียดตามคำแนะนำของผู้ผลิต; ราน้ำค้างองุ่น: ใช้แบบผสมกับสารคู่ผสมที่ได้ผลเสมอ",
  "FRAC (หน้า CAA) ราน้ำค้างองุ่น (ไม่ใช่ทุเรียน): ไม่เกิน 50% ของจำนวนพ่นที่ตั้งใจ และไม่เกิน 4 ครั้งต่อรอบปลูก (3 ครั้งในพื้นที่ที่ดื้อสูง)",
  src=FR + ";frac_web_caa_2026",
  notes="สวพ.6 2565 แนะนำ dimethomorph+mancozeb ทาแผลรากเน่าโคนเน่า (สารผสม 40 + M 03) ดู recommendations.csv"),
f("55", "H6", "GWT-1 inhibitors (pyridine carboxylates)", "โปรตีน GWT-1 ในการสร้าง glycosylphosphatidylinositol-anchor", "ไม่ทราบการดื้อ ความเสี่ยงปานกลาง (Medium Risk)",
  "", RMR, notes="สาร: aminopyrifen"),

# I melanin
f("16.1", "I1", "MBI-R (Melanin Biosynthesis Inhibitors – Reductase)", "reductase ในการสังเคราะห์เมลานินของผนังเซลล์", "ไม่ทราบการดื้อ (resistance not known)",
  "", "", notes="สาร: fthalide, pyroquilon, tricyclazole"),
f("16.2", "I2", "MBI-D (Melanin Biosynthesis Inhibitors – Dehydratase)", "dehydratase ในการสังเคราะห์เมลานิน", "ปานกลาง (Medium Risk)",
  "FRAC 2026: พบการดื้อแล้ว; สาร: carpropamid, diclocymet, fenoxanil", RMR),
f("16.3", "I3", "MBI-P (Melanin Biosynthesis Inhibitors – Polyketide synthase)", "polyketide synthase ในการสังเคราะห์เมลานิน", "ไม่ทราบการดื้อ (resistance not known)",
  "", "", notes="สาร: tolprocarb มีฤทธิ์ต่อแบคทีเรียและเชื้อราเพิ่มผ่านการกระตุ้นภูมิพืช"),

# J RNAi
f("57", "J1", "RNAi-fungicides", "CYP51 (ERG11) ของ Erysiphe necator ผ่านกลไก RNA interference", "ไม่ทราบการดื้อ ความเสี่ยงปานกลาง (Medium Risk)",
  "", "", notes="สาร: erysichrona"),

# P host defence inducers
f("P 01", "P 01", "benzo-thiadiazole (BTH), salicylate-related", P_TGT, P_RISK, "", "", notes="สาร: acibenzolar-S-methyl"),
f("P 02", "P 02", "benzisothiazole, salicylate-related", P_TGT, P_RISK, "", "", notes="สาร: probenazole (มีฤทธิ์ต่อแบคทีเรียและเชื้อราด้วย)"),
f("P 03", "P 03", "thiadiazole-carboxamide, salicylate-related", P_TGT, P_RISK, "", "", notes="สาร: tiadinil, isotianil"),
f("P 04", "P 04", "polysaccharide elicitors", P_TGT, P_RISK, "", "", notes="สาร: laminarin"),
f("P 05", "P 05", "anthraquinone elicitors (plant extract)", P_TGT, P_RISK, "", "", notes="สาร: extract from Reynoutria sachalinensis"),
f("P 06", "P 06", "microbial elicitors", P_TGT, P_RISK, "", "", notes="สาร: Bacillus mycoides isolate J; cell walls of Saccharomyces cerevisiae LAS117"),
f("P 07", "P 07", "phosphonates (ethyl phosphonates; phosphorous acid and salts)", P_TGT,
  "ต่ำ (Low Risk) FRAC 2026; กรมวิชาการเกษตร 2562: ความเสี่ยงต่ำ",
  "FRAC 2026: มีรายงานการดื้อไม่กี่กรณีในเชื้อไม่กี่ชนิด; สาร: fosetyl-Al, phosphorous acid and salts (กรดฟอสโฟนิก) จัดใหม่จาก U33 ในปี 2561 (2018)",
  "กรมวิชาการเกษตร (สวพ.6 2565 อ้างคำแนะนำปี 2560): โรครากเน่าโคนเน่าระยะเริ่มต้น พ่นฟอสอีทิล-อะลูมิเนียมทุก 7 วัน ใช้สลับกับเมทาแลกซิล (FRAC 4)",
  effect="กรมวิชาการเกษตร 2562: กระตุ้นให้พืชแข็งแรง สร้างขบวนการป้องกัน",
  src=FR + ";doa_disease_2562;doa_oard6_rootrot_2565",
  notes="[อนุมาน] ฟอสอีทิล-อะลูมิเนียมกับกรดฟอสโฟนิกอยู่กลุ่ม P 07 เดียวกัน การเปลี่ยนระหว่างสองตัวไม่ใช่การสลับกลุ่ม; เอกสารกรมวิชาการเกษตร 2562 ยังใช้รหัสเก่า 33 ควบคู่"),
f("P 08", "P 08", "isothiazole (isothiazolylmethyl ether), salicylate-related", P_TGT + " กระตุ้น SAR ทั้งก่อนและหลัง SA", P_RISK, "", "", notes="สาร: dichlobentiazox"),
f("P 09", "P 09", "peptide elicitors (flagellin peptide)", P_TGT, P_RISK, "", "", notes="สาร: Flg22-Bt peptide"),
f("P 10", "P 10", "defence priming agents (ascaroside)", P_TGT, P_RISK, "", "", notes="สาร: ascr#18"),
f("P 11", "P 11", "SAR elicitor, plant extract (trimethylglycine)", P_TGT + " กระตุ้นยีน PR protein และไฟโตอเล็กซิน", P_RISK, "", "", notes="สาร: beet extract (Beta vulgaris)"),

# U unknown
f("27", "U", "cyanoacetamide-oxime", "ไม่ทราบ", "ต่ำถึงปานกลาง (Low to Medium Risk) มีรายงานอ้างการดื้อ", "", RMR, notes="สาร: cymoxanil"),
f("34", "U", "phthalamic acids", "ไม่ทราบ", "ไม่ทราบการดื้อ (resistance not known)", "", "", notes="สาร: tecloftalam (สารฆ่าแบคทีเรีย)"),
f("35", "U", "benzotriazines", "ไม่ทราบ", "ไม่ทราบการดื้อ (resistance not known)", "", "", notes="สาร: triazoxide"),
f("36", "U", "benzene-sulfonamides", "ไม่ทราบ", "ไม่ทราบการดื้อ (resistance not known)", "", "", notes="สาร: flusulfamide"),
f("37", "U", "pyridazinones", "ไม่ทราบ", "ไม่ทราบการดื้อ (resistance not known)", "", "", notes="สาร: diclomezine"),
f("U 06", "U", "phenyl-acetamide", "ไม่ทราบ", "พบการดื้อใน Sphaerotheca (FRAC ไม่ได้ระบุระดับ)", "", RMR, notes="สาร: cyflufenamid"),
f("U 12", "U", "guanidines", "การทำลายเยื่อหุ้มเซลล์ (เสนอ)", "ต่ำถึงปานกลาง (Low to Medium Risk) พบการดื้อใน Venturia inaequalis", "",
  "FRAC 2026: แนะนำให้มีการจัดการความต้านทาน (Resistance Management recommended)", notes="สาร: dodine"),
f("U 13", "U", "thiazolidine (cyano-methylene-thiazolidines)", "ไม่ทราบ", "พบการดื้อใน Sphaerotheca และ Podosphaera xanthii (FRAC ไม่ได้ระบุระดับ)", "", RMR, notes="สาร: flutianil"),
f("U 14", "U", "pyrimidinone-hydrazones", "ไม่ทราบ", "ไม่ทราบการดื้อ (resistance not known)", "", "", notes="สาร: ferimzone (เดิม C5)"),
f("U 16", "U", "4-quinolyl-acetates", "การหายใจ: complex III cytochrome bc1 ไม่ทราบตำแหน่งจับ (เสนอ)", "ไม่ทราบ แต่คาดว่าปานกลาง",
  "FRAC 2026: ไม่ดื้อข้ามกับ QoI; สาร: tebufloquin", RMR),
f("U 17", "U", "tetrazolyloximes", "ไม่ทราบ", "ไม่ทราบการดื้อ (resistance not known)",
  "FRAC 2026: ไม่ดื้อข้ามกับ PA (4) QoI (11) และ CAA (40); สาร: picarbutrazox", ""),
f("U 18", "U", "glucopyranosyl antibiotics", "ไม่ทราบ (ยับยั้ง trehalase) เสนอว่าชักนำภูมิพืชผ่านทรีฮาโลส", "ไม่ทราบการดื้อ (resistance not known)",
  "", "", notes="สาร: validamycin (เดิม H3 รหัส 26)"),
f("U 19", "U", "nereistoxin analogues", "ไม่ทราบ", "ไม่ทราบการดื้อ (resistance not known)",
  "FRAC 2026: ไม่ดื้อข้ามกับ DMI (3) QoI (11) SDHI (7); สาร: cartap", "",
  notes="คาร์แทปอยู่ใน IRAC กลุ่ม 14 ด้วย"),
f("NC", "ไม่ระบุ", "diverse: mineral oils, organic oils, inorganic salts, material of biological origin", "ไม่ทราบ", "ไม่ทราบการดื้อ (resistance not known)",
  "", "", notes="NC = not classified"),

# M multi-site
f("M 01", "M", "inorganic: copper (different salts) รวมสารประกอบทองแดงอินทรีย์", M_TGT, M_RISK,
  "", "", effect="กรมวิชาการเกษตร 2562: เข้าทำลายหลายจุด ยังไม่มีรายงานการดื้อของเชื้อ",
  src=FR + ";doa_disease_2562", notes=M_NOTE),
f("M 02", "M", "inorganic: sulphur", M_TGT, M_RISK, "", "", notes=M_NOTE + "; กำมะถันอยู่ใน IRAC UN ด้วย"),
f("M 03", "M", "dithiocarbamates and relatives", M_TGT, M_RISK, "", "",
  effect="กรมวิชาการเกษตร 2562: เข้าทำลายหลายจุด ยังไม่มีรายงานการดื้อของเชื้อ",
  src=FR + ";doa_disease_2562",
  notes=M_NOTE + "; สาร: amobam, ferbam, mancozeb, maneb, metiram, propineb, thiram, zinc thiazole, zineb, ziram; แมนโคเซบอยู่ใน IRAC UN ด้วย"),
f("M 04", "M", "phthalimides", M_TGT, M_RISK, "", "", notes=M_NOTE + "; สาร: captan, captafol, folpet"),
f("M 05", "M", "chloronitriles (phthalonitriles)", M_TGT + " (ไม่ระบุกลไก)", M_RISK, "", "", notes=M_NOTE + "; สาร: chlorothalonil"),
f("M 06", "M", "sulfamides", M_TGT, M_RISK, "", "", notes=M_NOTE + "; สาร: dichlofluanid, tolylfluanid"),
f("M 07", "M", "bis-guanidines", M_TGT + " (ทำลายเยื่อหุ้ม คล้ายสารซักฟอก)", M_RISK, "", "", notes=M_NOTE + "; สาร: guazatine, iminoctadine"),
f("M 08", "M", "triazines", M_TGT + " (ไม่ระบุกลไก)", M_RISK, "", "", notes=M_NOTE + "; สาร: anilazine"),
f("M 09", "M", "quinones (anthraquinones)", M_TGT, M_RISK, "", "", notes=M_NOTE + "; สาร: dithianon"),
f("M 10", "M", "quinoxalines", M_TGT, M_RISK, "", "", notes=M_NOTE + "; สาร: chinomethionat/quinomethionate (อยู่ใน IRAC UN ด้วย)"),
f("M 11", "M", "maleimide", M_TGT, M_RISK, "", "", notes=M_NOTE + "; สาร: fluoroimide"),
f("M 12", "M", "thiocarbamate", M_TGT, M_RISK, "", "", notes=M_NOTE + "; สาร: methasulfocarb จัดใหม่จาก U42 ในปี 2561 (2018)"),
f("M 13", "M", "inorganic: zinc oxide", M_TGT, M_RISK, "", "", notes=M_NOTE + "; สาร: zinc oxide"),

# BM
f("BM 01", "BM", "Biologicals with multiple modes of action: plant extracts",
  "หลายกลไก: กระทบตัวขนส่งไอออนที่เยื่อหุ้ม คีเลต กระทบสปอร์และท่องอก ทำลายเยื่อหุ้มเซลล์และผนังเซลล์ ชักนำภูมิพืช (แตกต่างตามชนิดสารสกัด)",
  "ไม่ทราบการดื้อ (resistance not known)", "", "",
  notes="สาร: BLAD (สารสกัดใบเลี้ยงลูพิน เดิม M12), สารสกัด Swinglea glutinosa, น้ำมันทีทรี Melaleuca alternifolia (เดิม F7), น้ำมันพืช eugenol geraniol thymol"),
f("BM 02", "BM", "Biologicals with multiple modes of action: microbial (living microbes, extracts or metabolites)",
  "หลายกลไก (ไม่ใช่ทุกข้อใช้กับทุกชนิด): แข่งขัน เป็นปรสิตของเชื้อรา (mycoparasitism) สร้างสารปฏิชีวนะ ทำลายเยื่อหุ้มด้วยลิโพเปปไทด์ เอนไซม์ย่อยสลาย ชักนำภูมิพืช",
  "ไม่ทราบการดื้อ (resistance not known)", "", "",
  notes="สารรวม Trichoderma spp. (เช่น T. asperellum, T. afroharzianum, T. virens, T. atroviride), Bacillus amyloliquefaciens/B. subtilis/B. velezensis, Clonostachys, Pseudomonas, Streptomyces ฯลฯ; FRAC 2026 ระบุ B. subtilis เป็นชื่อพ้องเดิมของ B. amyloliquefaciens"),
f("BM 03", "BM", "Biologicals with multiple modes of action: purified metabolites",
  "หลายกลไก: ยับยั้ง beta-1,3-glucan synthase และ chitin synthase ทำลายเยื่อหุ้มและไมโทคอนเดรีย รบกวนวิถี D-mannose หรือเมแทบอลิซึมไขมัน",
  "ไม่ทราบการดื้อ (resistance not known)", "", "",
  notes="สาร: cinnamaldehyde, D-tagatose, choline pelargonate"),
]
