# คู่มือกลุ่มสารและการสลับกลุ่ม (moa_group_guide, ai_properties, pest_resistance)

- ผู้ทำ: durian-expert วันที่ 9 ธันวาคม 2569
- ไฟล์ทั้งสามสร้างจากสคริปต์นอกโปรเจกต์ (scratchpad ของรอบนี้) ไม่ได้แก้ไฟล์เดิมใน data/ (CSV ห้าไฟล์ README.md moa_index.csv registered_products* และ _build/)
- UTF-8 มี BOM หัวคอลัมน์อังกฤษ snake_case ช่องที่มีหลายค่าคั่นด้วย `;` ค่า `verification_status` ใช้ชุดเดียวกับ README.md เดิม
- ข้อความในวงเล็บ [อนุมาน] เป็นการอนุมานของผู้ทำ ไม่ได้มาจากแหล่ง

## ไฟล์และคอลัมน์

### moa_group_guide.csv (134 แถว: IRAC 42 กลุ่ม + แถวกติกาทั่วไป 1, FRAC 90 รหัส + แถวกติกาทั่วไป 1)

`moa_system`; `group_code` รหัสกลุ่มหลักตาม IRAC v11.5 และ FRAC 2026 (ALL = กติกาทั่วไปของระบบนั้น ให้แอปใช้คู่กับทุกกลุ่ม); `subgroup` กลุ่มย่อยของ IRAC หรือรหัส MOA ของ FRAC (A1, C3 ฯลฯ); `group_name`; `target_site` เป้าหมายที่สารออกฤทธิ์; `effect_on_pest` ผลต่อศัตรู ขึ้นต้นด้วยชื่อแหล่ง (IRAC: / กรมวิชาการเกษตร 2566: / FRAC:) ว่าง = แหล่งไม่ได้บอก; `speed_of_action` ความเร็ว (IRAC ให้เป็นคำกล่าวระดับหมวด ไม่ใช่รายกลุ่ม FRAC ไม่ได้ให้); `resistance_risk` (IRAC ไม่ได้กำหนดรายกลุ่ม); `cross_resistance_groups` การดื้อข้ามและกลุ่มที่ห้ามนับเป็นการสลับ; `rotation_guidance`; `max_applications_or_limits`; `source_ids`; `verification_status`; `notes`

ข้อควรรู้สำหรับแอป:
- นับการพ่นซ้ำตาม `group_code` หลัก ไม่ใช่กลุ่มย่อย (IRAC ข้อ 7.4) ยกเว้นกลุ่มที่ IRAC ระบุว่าสลับกันเองได้: 8, 13, UN, UNB, UNE, UNF, UNM, UNP, UNV
- แถว IRAC ALL มีสถานะ "แหล่งข้อมูลขัดแย้งกัน" เพราะจำนวนครั้งสูงสุดของกลุ่มเดิมในหนึ่งช่วงพ่นต่างกัน: IRAC (อ้างข้อความฉลากของ CropLife) แนะนำไม่เกิน 2 ครั้ง กรมวิชาการเกษตร 2566 ให้ไม่เกิน 3 ครั้งใน 1 ชั่วอายุ ผู้ทำไม่ได้เลือกแทน
- ตัวเลขจำนวนครั้งสูงสุดของ FRAC (QoI, SDHI, SBI, CAA) เป็นของพืชอื่น (องุ่น แอปเปิล ธัญพืช) FRAC ไม่มีคำแนะนำเฉพาะทุเรียน ห้ามใช้ตัวเลขนั้นเป็นกติกาทุเรียนโดยตรง
- กลุ่ม FRAC M: แหล่งไม่ได้เขียนว่ายกเว้นจากการสลับ จึงไม่ได้ใส่ข้อยกเว้น
- สารบางตัวอยู่ทั้ง IRAC และ FRAC (mancozeb, sulfur, chinomethionat, cartap, fenazaquin, fenpyroximate, tolfenpyrad) ระบุใน notes
- แถวที่ขัดแย้ง 2 แถว: IRAC ALL (จำนวนครั้ง) และ FRAC 6 (เป้าหมายตาม FRAC 2026 ต่างจากตารางกรมวิชาการเกษตร 2562)

### ai_properties.csv (43 แถว ตรงกับ active_ingredients.csv มีแหล่ง 39 แถว)

`active_ingredient_id`; `systemic_or_contact` ดูดซึมหรือสัมผัส พร้อมข้อความต้นฉบับ PPDB ในวงเล็บ; `plant_mobility` การเคลื่อนที่ในพืช (ว่าง = PPDB ไม่ได้บอก); `bee_toxicity` ค่า LD50 ผึ้งพร้อมระดับที่ PPDB ให้ และคำเตือนของกรมวิชาการเกษตรถ้ามี; `natural_enemy_toxicity` ระดับพิษต่อศัตรูธรรมชาติตาม PPDB; `phytotoxicity_notes` ความเป็นพิษต่อพืช (ว่าง = ไม่พบในแหล่งที่ตรวจ); `source_ids`; `verification_status`; `notes` (รวมวันที่ PPDB ปรับปรุงหน้า)

ข้อควรรู้:
- ค่าศัตรูธรรมชาติของ PPDB เป็นการทดสอบมาตรฐานยุโรป (ไรตัวห้ำ Typhlodromus pyri แตนเบียน Aphidius ด้วงเต่า แมลงช้างปีกใส ด้วงดิน) ไม่ใช่ชนิดในสวนทุเรียนไทย
- ค่าพืชไม่ใช่เป้าหมาย (non-target plants ER50) ของ PPDB ไม่ใช่ความปลอดภัยต่อทุเรียน จึงไม่ได้ใส่ในช่อง phytotoxicity_notes
- ไม่ได้นำช่อง MoA ของ PPDB มาจัดกลุ่ม เพราะบางหน้าเขียนต่างจาก IRAC (เช่น neonicotinoid เขียนว่า channel blocker แต่ IRAC จัดเป็น competitive modulator กลุ่ม 4A) ให้ใช้กลุ่มจาก IRAC/FRAC
- acetamiprid สถานะขัดแย้ง: PPDB จัดพิษต่อผึ้งปานกลาง กรมวิชาการเกษตร 2566 ว่ามีพิษร้ายแรงต่อผึ้ง

### pest_resistance.csv (46 แถว = แมลงและไรทั้งหมดใน pests.csv)

`pest_id`; `scientific_name` (คัดจาก pests.csv เพื่ออ่านง่าย); `irac_page_url` ว่าง = ไม่มีหน้า; `resistant_groups` กลุ่ม IRAC ที่หน้าเว็บระบุว่ามีรายงานการดื้อ; `country_or_region`; `rotation_guidance`; `source_ids`; `verification_status`; `notes`

- มีหน้า IRAC 3 ชนิด: Helicoverpa armigera, Aphis gossypii, Megalurothrips sjostedti (หน้านี้ไม่มีข้อมูลการดื้อ) อีก 43 ชนิดตรวจแล้วไม่มีหน้า
- ไม่มีข้อมูลการดื้อในประเทศไทยในหน้าเหล่านี้ ข้อมูลใกล้ที่สุดคือการดื้อ R81T ต่อ 4A และ 4C ของเพลี้ยอ่อนฝ้ายใน "South-East Asia"
- ชนิดใกล้เคียงที่ IRAC มีหน้า (เช่น Tetranychus urticae, Scirtothrips perseae) ไม่ได้นำข้อมูลมาใช้ ระบุไว้ใน notes
- โรคพืช 10 รายการไม่อยู่ในไฟล์นี้ (IRAC ครอบคลุมเฉพาะแมลงและไร) FRAC ไม่มีหน้ารายเชื้อแบบเดียวกัน (มี pathogen risk list ซึ่งยังไม่ได้เปิดอ่าน)

## แหล่งที่ใช้

แหล่งเดิมใน sources.csv ที่ใช้: doa_disease_2562, doa_insect_2562, doa_oard6_rootrot_2565, doa_safe_2566, frac_code_list_2026, irac_moa_v11_5_2026

แหล่งใหม่ (รูปแบบเดียวกับ sources.csv):

| id | author_or_org | year | title | publisher | doi_or_url | accessed_date |
|---|---|---|---|---|---|---|
| frac_web_qoi_2026 | FRAC QoI Fungicides Working Group | 2026 | QoI Fungicides: General Use Recommendations (reviewed January 2024) and crop recommendations | FRAC | https://www.frac.info/frac-teams/working-groups/qol-fungicides | 2026-12-09 |
| frac_web_sdhi_2026 | FRAC SDHI Fungicides Working Group | 2026 | SDHI Fungicides: General Use Recommendations (updated March 2022) and crop recommendations | FRAC | https://www.frac.info/frac-teams/working-groups/sdhi-fungicides | 2026-12-09 |
| frac_web_sbi_2026 | FRAC SBI Fungicides Working Group | 2026 | SBI Fungicides: General Use Recommendations and crop recommendations | FRAC | https://www.frac.info/frac-teams/working-groups/sbi-fungicides | 2026-12-09 |
| frac_web_pa_2026 | FRAC Phenylamides Expert Forum | 2026 | Phenylamides: General Use Recommendations (last updated March 2020) | FRAC | https://www.frac.info/frac-teams/expert-fora/phenylamides | 2026-12-09 |
| frac_web_mbc_2026 | FRAC Benzimidazoles Expert Forum | 2026 | Benzimidazoles: General Use Recommendations | FRAC | https://www.frac.info/frac-teams/expert-fora/benzimidazoles | 2026-12-09 |
| frac_web_caa_2026 | FRAC CAA Fungicides Working Group | 2026 | CAA Fungicides: General Use Recommendations (reviewed January 2024) and grape downy mildew recommendations | FRAC | https://www.frac.info/frac-teams/working-groups/caa-fungicides | 2026-12-09 |
| irac_web_pest_index_2026 | IRAC International | 2026 | Resistance information by pest (index of 55 pest pages) | IRAC | https://irac-online.org/pests/ | 2026-12-09 |
| irac_web_pest_harmigera_2026 | IRAC International | 2026 | Pest page: Helicoverpa armigera | IRAC | https://irac-online.org/pests/helicoverpa-armigera/ | 2026-12-09 |
| irac_web_pest_agossypii_2026 | IRAC International | 2026 | Pest page: Aphis gossypii | IRAC | https://irac-online.org/pests/aphis-gossypii/ | 2026-12-09 |
| irac_web_pest_msjostedti_2026 | IRAC International | 2026 | Pest page: Megalurothrips sjostedti | IRAC | https://irac-online.org/pests/megalurothrips-sjostedti/ | 2026-12-09 |
| irac_poster_agossypii_2019 | IRAC Sucking Pest Working Group | 2019 | Cotton Aphid (Aphis gossypii) IRM poster, December 2019, Version 3 | IRAC | https://irac-online.org/documents/aphis-gossypii-irm-poster/ | 2026-12-09 |
| ppdb_631 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for thiamethoxam (page last updated 21/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/631.htm | 2026-12-09 |
| ppdb_397 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for imidacloprid (page last updated 21/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/397.htm | 2026-12-09 |
| ppdb_1195 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for dinotefuran (page last updated 29/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/1195.htm | 2026-12-09 |
| ppdb_171 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for clothianidin (page last updated 23/10/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/171.htm | 2026-12-09 |
| ppdb_11 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for acetamiprid (page last updated 11/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/11.htm | 2026-12-09 |
| ppdb_415 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for lambda_cyhalothrin (page last updated 24/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/415.htm | 2026-12-09 |
| ppdb_205 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for deltamethrin (page last updated 19/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/205.htm | 2026-12-09 |
| ppdb_74 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for beta_cyfluthrin (page last updated 21/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/74.htm | 2026-12-09 |
| ppdb_115 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for carbaryl (page last updated 02/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/115.htm | 2026-12-09 |
| ppdb_121 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for carbosulfan (page last updated 20/05/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/121.htm | 2026-12-09 |
| ppdb_212 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for diazinon (page last updated 23/10/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/212.htm | 2026-12-09 |
| ppdb_421 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for malathion (page last updated 19/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/421.htm | 2026-12-09 |
| ppdb_154 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for chlorpyrifos (page last updated 20/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/154.htm | 2026-12-09 |
| ppdb_316 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for fipronil (page last updated 22/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/316.htm | 2026-12-09 |
| ppdb_321 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for flonicamid (page last updated 05/12/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/321.htm | 2026-12-09 |
| ppdb_100 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for buprofezin (page last updated 01/12/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/100.htm | 2026-12-09 |
| ppdb_562 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for pymetrozine (page last updated 30/10/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/562.htm | 2026-12-09 |
| ppdb_547 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for propargite (page last updated 12/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/547.htm | 2026-12-09 |
| ppdb_30 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for amitraz (page last updated 14/05/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/30.htm | 2026-12-09 |
| ppdb_385 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for hexythiazox (page last updated 05/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/385.htm | 2026-12-09 |
| ppdb_444 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for metalaxyl (page last updated 20/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/444.htm | 2026-12-09 |
| ppdb_363 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for fosetyl_aluminium (page last updated 25/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/363.htm | 2026-12-09 |
| ppdb_1738 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for phosphonic_acid (page last updated 19/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/1738.htm | 2026-12-09 |
| ppdb_177 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for copper_oxychloride (page last updated 15/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/177.htm | 2026-12-09 |
| ppdb_175 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for copper_hydroxide (page last updated 04/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/175.htm | 2026-12-09 |
| ppdb_176 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for cuprous_oxide (page last updated 20/10/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/176.htm | 2026-12-09 |
| ppdb_605 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for sulfur (page last updated 01/12/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/605.htm | 2026-12-09 |
| ppdb_424 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for mancozeb (page last updated 18/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/424.htm | 2026-12-09 |
| ppdb_116 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for carbendazim (page last updated 22/10/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/116.htm | 2026-12-09 |
| ppdb_66 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for benomyl (page last updated 14/05/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/66.htm | 2026-12-09 |
| ppdb_382 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for hexaconazole (page last updated 15/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/382.htm | 2026-12-09 |
| ppdb_610 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for tebuconazole (page last updated 03/12/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/610.htm | 2026-12-09 |
| ppdb_353 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for flutriafol (page last updated 23/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/353.htm | 2026-12-09 |
| ppdb_536 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for prochloraz (page last updated 22/10/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/536.htm | 2026-12-09 |
| ppdb_54 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for azoxystrobin (page last updated 07/12/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/54.htm | 2026-12-09 |
| ppdb_664 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for trifloxystrobin (page last updated 18/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/664.htm | 2026-12-09 |
| ppdb_564 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for pyraclostrobin (page last updated 05/12/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/564.htm | 2026-12-09 |
| ppdb_566 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for pyrazophos (page last updated 11/05/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/566.htm | 2026-12-09 |
| ppdb_1210 | University of Hertfordshire, Agriculture & Environment Research Unit (AERU) | 2026 | PPDB: Pesticide Properties DataBase report for penthiopyrad (page last updated 01/11/2026) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/1210.htm | 2026-12-09 |

หมายเหตุวิธีอ่านแหล่งเว็บ: หน้า frac.info, irac-online.org และ PPDB เปิดอ่านผ่านเครื่องมือดึงหน้าเว็บที่สรุปเนื้อหาด้วยโมเดลขนาดเล็ก ข้อความอ้างอิงจึงอาจไม่ตรงตัวอักษรทุกคำ ตัวเลขและระดับที่ใส่ไว้ตรวจซ้ำได้ที่ URL ข้างต้น ส่วน IRAC v11.5 FRAC Code List 2026 เอกสารกรมวิชาการเกษตร และโปสเตอร์ Aphis gossypii อ่านจากข้อความที่ถอดจาก PDF โดยตรง

## สิ่งที่ทำแล้ว

- ข้อ 1: IRAC ครบทุกกลุ่มหลักใน v11.5 (42 กลุ่ม รวม UN ทั้ง 7) FRAC ครบทุกรหัสใน Code List 2026 (90 รหัส รวม P 01-11, U, NC, M 01-13, BM 01-03) เป้าหมาย การดื้อข้าม และความเสี่ยงมาจากตารางต้นฉบับ ผลต่อศัตรูของ IRAC เติมจากคำอธิบายของกรมวิชาการเกษตร 2566 กติกาการสลับหรือจำนวนครั้งเฉพาะกลุ่มจากหน้าเว็บ FRAC มี 9 รหัส (1, 3, 4, 5, 7, 11, 11A, 17, 40)
- คำแนะนำทุเรียนของกรมวิชาการเกษตรที่เกี่ยวกับการสลับ: ฟอสอีทิล-อะลูมิเนียม (P 07) สลับกับเมทาแลกซิล (4) สำหรับรากเน่าโคนเน่า และข้อห้ามผสมสารรหัส FRAC เดียวกัน ใส่ในแถว FRAC 4, P 07 และ FRAC ALL
- ข้อ 2: 39 จาก 43 สาร มีข้อมูลจาก PPDB
- ข้อ 3: ตรวจครบ 46 ชนิด

## สิ่งที่ยังไม่ได้ทำหรือหาแหล่งไม่ได้

- คำแนะนำรายกลุ่มของ FRAC ที่ยังไม่ได้เปิดอ่าน: AP (กลุ่ม 9 ลิงก์ที่ลองเปิดได้ 404) Dicarboximides (2) OSBPI (49) และ FRAC pathogen risk list
- IRAC: เอกสาร Group 4 IRM Guidelines, Sucking Pest IRM Guidelines, Lepidoptera MoA poster ยังไม่ได้เปิดอ่าน
- ความเร็วการออกฤทธิ์รายกลุ่มของ FRAC และผลต่อเชื้อ (เช่น ยับยั้งการงอกของสปอร์) มีเฉพาะที่แหล่งระบุ (QoI, ฟอสโฟเนต, MBC, DMI, M) กลุ่มอื่นเว้นว่าง
- ai_properties: petroleum_oil (PPDB แยกหลาย CAS แต่ฐานข้อมูลไม่มี CAS) trichoderma_spp, bacillus_subtilis (ต้องใช้ BPDB ซึ่งยังไม่ได้เปิด) luminous_mushroom (ไม่ทราบชนิด)
- ความเป็นพิษต่อทุเรียน (phytotoxicity) ไม่พบในเอกสารกรมวิชาการเกษตรที่ตรวจ และ PPDB มีเฉพาะมาลาไทออน (ไม้ประดับ) ข้อความเรื่องทองแดง กำมะถัน และน้ำมันปิโตรเลียมทำให้ใบไหม้ใน active_ingredients.csv ยังเป็น [จากความจำ]
- พิษต่อผึ้งชันโรงและแมลงผสมเกสรทุเรียน (ค้างคาว ผึ้งพื้นเมือง) ไม่มีในแหล่งที่ตรวจ ยกเว้นผึ้งชันโรงบางชนิดใน PPDB
- ฉลากผลิตภัณฑ์จริงในไทยยังไม่ได้ตรวจ จำนวนครั้งสูงสุดต่อฤดูสำหรับทุเรียนควรยึดฉลาก
