# ค้นคว้าเติมช่องว่างข้อมูล: ระยะห่างการพ่น ความยาวรุ่น และพิษต่อผึ้ง

ผู้ค้น: durian-expert (ร่วมกับ agent ย่อย 2 ตัวที่ค้นหัวข้อ 4 และ 5) วันที่ค้น 11 ธ.ค. 2569 (2026-12-11)
ขอบเขต: เติมช่องว่างใน data/spray_intervals.csv, data/pest_life_cycle.csv, data/active_ingredients.csv **ไฟล์นี้เป็นรายงานเท่านั้น ยังไม่ได้แก้ CSV** เจ้าของต้องตัดสินใจก่อนนำค่าไปใส่

## วิธีอ่านตาราง

- สถานะการตรวจสอบ ใช้ 1 ใน 3 ค่า: "ยืนยันจากแหล่งที่เปิดอ่าน" / "แหล่งข้อมูลขัดแย้งกัน" / "จากความจำ ยังไม่ได้ยืนยัน" และเขียน "ไม่พบ" เมื่อไม่มีค่า
- ประเภทข้อความ: (ก) งานวิจัย (ข) คำแนะนำทางการของหน่วยงานรัฐ (ค) แนวปฏิบัติที่ยังไม่มีงานวิจัยรองรับ (ง) อนุมานของผู้ค้น
- ลำดับความน่าเชื่อถือที่ใช้: เอกสารราชการไทย/งานวิจัยตีพิมพ์ > ฐานข้อมูลสากล (PPDB, EPA, IRAC/FRAC) > คู่มือส่งเสริมของมหาวิทยาลัย > เว็บทั่วไป/บริษัท (ไม่ใช้เป็นแหล่งหลัก)
- เมื่อแหล่งขัดกัน เสนอค่าที่ปลอดภัยกว่า (ระยะสั้นกว่า สลับกลุ่มเร็วกว่า เตือนมากกว่า) และระบุทั้งสองค่า
- "จำนวนแหล่งที่ยืนยัน" นับเฉพาะแหล่งที่เปิดอ่านต้นฉบับจริงและเป็นอิสระต่อกัน ถ้ามี 1 แหล่งเขียน "1 (แหล่งเดียว)"

---

## หัวข้อ 1 ระยะห่างการพ่นของ 5 โรคที่ยังว่าง

สรุป: ไม่พบระยะห่างที่เขียนไว้สำหรับ **ทุเรียน** โดยตรงเลยทั้ง 5 โรค สิ่งที่พบเป็นค่าจากพืชอื่นหรือโรคใกล้เคียง (ข้อจำกัดเขียนไว้ทุกแถว) ข้อเสนอคือใส่ค่าเป็น "ค่าประมาณจากพืชอื่น" และให้ผู้ใช้แก้ได้ ยกเว้นราสีชมพูที่ยังไม่พบเลย

| target_id | ค่าที่เสนอ | หน่วย | แหล่ง (source_id + URL/ไฟล์ + หน้า/บรรทัด) | สถานะการตรวจสอบ | จำนวนแหล่งที่ยืนยัน | ระดับความน่าเชื่อถือ | หมายเหตุ |
|---|---|---|---|---|---|---|---|
| pink_disease | ไม่พบ (คง user_setting) | - | ตรวจแล้วไม่มีตัวเลข: doa_disease_2562 หน้า 26; doa_oard8_2563 หน้า 59; KAU Centre for e-Learning (ยางพารา) https://celkau.in/crops/cashcrops/rubber/Pink.php ไม่มีระยะห่าง มีแต่ "Regular inspection ... July to September"; รายงานสถานการณ์ศัตรูพืชระบาด ณ 12 พ.ย. 2568 (ไฟล์บน opsmoac สระแก้ว) https://www.opsmoac.go.th/sakaeo-warning-files-472891791195 PDF หน้า 17 ให้ถากแผล ทาคอปเปอร์ออกซีคลอไรด์ แล้วพ่นคอปเปอร์ออกซีคลอไรด์หรือคาร์เบนดาซิม ไม่มีระยะห่าง | ไม่พบ | 0 | - | ค้นภาษาไทย อังกฤษ มาเลย์ เวียดนาม ทั้งทุเรียนและยางพารา (เชื้อเดียวกัน) ไม่พบตัวเลข; งานวาลิดามัยซินในยางพารา (AGRIS) มีแต่ชื่อเรื่อง |
| phomopsis_leaf_spot | 7-10 (ค่าประมาณจากพืชอื่น) | วัน | (1) doa_ew_rayong_2569a คณะทำงานพยากรณ์และเตือนภัยศัตรูพืช กรมวิชาการเกษตร "เตือนภัยการเกษตร ช่วงวันที่ 29 เม.ย.-12 พ.ค. 2569" https://www.opsmoac.go.th/rayong-warning-files-481191791083 PDF หน้า 7: มังคุด โรคใบจุด (Pestalotiopsis flagisetula) "คาร์เบนดาซิม ... หรือ แมนโคเซบ ... หรือ คอปเปอร์ออกซีคลอไรด์ ... พ่นทุก 7 - 10 วัน"; (2) vn_ppd_tbkt_2021 Cục Bảo vệ thực vật (เวียดนาม) TBKT 01-114:2021/BVTV PDF หน้า 4-5 (ppd.txt บรรทัด 141-152): โรคกิ่งแห้งยอดแห้งทุเรียน เชื้อหลัก Diaporthe durionigena (สกุลเดียวกับ Phomopsis) ต้นเป็นโรคหนักให้ตัดกิ่งแล้วพ่น hexaconazole หรือ dimethomorph+mancozeb "phun hai lần cách nhau 7 - 10 ngày" (พ่น 2 ครั้ง ห่างกัน 7-10 วัน) | ยืนยันจากแหล่งที่เปิดอ่าน (เป็นค่าจากพืช/โรคใกล้เคียง) | 2 (อิสระต่อกัน แต่ไม่ใช่โรคนี้ในทุเรียนทั้งคู่) | ต่ำ: (1) ต่างพืชต่างเชื้อ (2) ทุเรียนแต่เป็นโรคกิ่งแห้งไม่ใช่ใบจุด | (ข) ทั้งสองแหล่งเป็นคำแนะนำทางการ; การนำมาใช้กับใบจุดโฟมอปซิสในทุเรียนเป็น (ง); สารในแอปตอนนี้คือ carbendazim/benomyl (FRAC 1 เสี่ยงดื้อสูง) ตรงกับแหล่ง (1) |
| algal_leaf_spot | 7 (ต่ำสุด) ถึง 28 (สูงสุดตามฉลาก) ค่าประมาณจากพืชอื่น | วัน | (1) ir4_algal_2019 Vea E. & Palmer C. 2019. Algal Leaf Spot Efficacy & Literature Review (Cephaleuros virescens). IR-4 Environmental Horticulture Program https://ir4.cals.ncsu.edu/ehc/RegSupport/ResearchSummary/AlgalLeafSpotEfficacySummary2019.pdf หน้า 7-9 ตาราง 2-3: การทดลองบนแมกโนเลีย (Baysal-Gurel, TN 2017) พ่น copper oxychloride 3 ครั้ง "1 = Jul 19; 2 = Jul 26; 3 = Aug 2" (ห่างกัน 7 วัน) และอยู่ใน 3 กรรมวิธีที่ดีที่สุด; (2) ufifas_pp344_2018 Phillips D., Flor N.C., Harmon P.F. Algal Stem Blotch in Southern Highbush Blueberry in Florida. EDIS PP344 doi:10.32473/edis-pp344-2018 หน้า 3 (Disease Management): "reapplication intervals ranging from 7 to 28 days" ตามฉลาก และพ่นถี่ขึ้นเมื่ออากาศเหมาะต่อโรค | ยืนยันจากแหล่งที่เปิดอ่าน | 2 (ต่างพืชทั้งคู่ สหรัฐฯ) | ต่ำ: ต่างพืช ต่างประเทศ (1) เป็นการออกแบบการทดลองไม่ใช่คำแนะนำ | (ก)+(ข ต่างประเทศ); PP344 ระบุว่าคอปเปอร์ฆ่าเฉพาะส่วนขยายพันธุ์บนผิว ไม่รักษาแผลเดิม และระวังผสมคอปเปอร์กับสารที่เป็นกรด; เสนอค่าเริ่มต้น 14 วันไม่ได้เพราะไม่มีแหล่ง จึงเสนอเป็นช่วง 7-28 ให้ผู้ใช้เลือก |
| sooty_mold | 14 (ค่าประมาณจากพืชอื่น) | วัน | doa_ew_chonburi_2569 คณะทำงานพยากรณ์และเตือนภัยศัตรูพืช กรมวิชาการเกษตร "เตือนภัยการเกษตร ช่วงวันที่ 10-23 มิถุนายน 2569" https://www.opsmoac.go.th/chonburi-warning-files-481391791915 PDF หน้า 6: ลองกอง โรคราดำ (Capnodium sp., Meliola sp.) "1. พ่นน้ำเปล่าล้างคราบราดำ ... 2. พ่นสาร ... เบโนมิล 50% WP อัตรา 6 - 12 กรัมต่อน้ำ 20 ลิตร บนช่อผล ทุก 14 วัน 3. ... [คุม] แมลงปากดูด" | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | กลาง-ต่ำ: คำแนะนำทางการ แต่ต่างพืช | (ข); ในทุเรียน รายงานสถานการณ์ 12 พ.ย. 2568 หน้า 16 แนะนำแค่ล้างด้วยน้ำและคุมมด/แมลงปากดูด ไม่มีสารรา; ข้อเสนอเดิมในแอป "ระยะห่างตามแมลงต้นเหตุ" ยังเป็นหลักที่ถูก ค่า 14 วันใช้ได้เฉพาะเมื่อพ่นสารป้องกันกำจัดโรค; benomyl ต้องตรวจสถานะทะเบียนในไทย |
| fusarium_dieback | 7-10 (พ่น 2 ครั้ง) ค่าประมาณจากโรคใกล้เคียง | วัน | vn_ppd_tbkt_2021 (ดูแถว phomopsis) PDF หน้า 4-5: กิ่งแห้งยอดแห้งทุเรียน (Diaporthe durionigena, Lasiodiplodia theobromae, Colletotrichum sp.) พ่น hexaconazole หรือ dimethomorph+mancozeb 2 ครั้ง ห่างกัน 7-10 วัน; kkaj_fusarium_fungicide_2564 (มีอยู่แล้ว) เป็นงานห้องปฏิบัติการ ไม่มีระยะห่าง | ยืนยันจากแหล่งที่เปิดอ่าน (โรคใกล้เคียง ไม่ใช่ Fusarium) | 1 (แหล่งเดียว) | ต่ำ-กลาง: ทุเรียนจริง และเป็นคำแนะนำทางการของกรมอารักขาพืชเวียดนาม แต่เชื้อสาเหตุต่างจาก Fusarium solani ที่ไทยรายงาน | (ข ต่างประเทศ); ใช้ได้กับอาการกิ่งแห้งที่ยังไม่ยืนยันเชื้อ [ง]; สภาพอากาศเวียดนามที่ราบสูงต่างจากตราด |

---

## หัวข้อ 2 ราแป้ง: ระยะห่างของสารอื่นนอกจากกำมะถัน

สารในแอปสำหรับราแป้งตอนนี้คือ sulfur (M 02, มีระยะ 7 วันแล้ว) และ benomyl (FRAC 1) ไม่พบเอกสารไทยหรือทุเรียนที่ให้ระยะห่างของ benomyl/carbendazim สำหรับราแป้ง ที่พบเป็นงานวิจัยราแป้งมะม่วง (Oidium/Pseudoidium ต่างพืช)

| target_id | ค่าที่เสนอ | หน่วย | แหล่ง | สถานะการตรวจสอบ | จำนวนแหล่งที่ยืนยัน | ระดับความน่าเชื่อถือ | หมายเหตุ |
|---|---|---|---|---|---|---|---|
| powdery_mildew + สารดูดซึม (FRAC 3 DMI, FRAC 11) | 10 | วัน | (1) reuveni2018_cropprot Reuveni M., Gur L., Farber A. 2018. Development of improved disease management for powdery mildew on mango trees in Israel. Crop Protection doi:10.1016/j.cropro.2017.07.017 บทคัดย่อ (อ่านผ่าน AGRIS https://agris.fao.org/search/en/records/65e00f594c5aef494fe7d8d4): คำแนะนำเดิม "spray at 14-d intervals" แต่ "fungicides applied to panicles at 10-d intervals ... improved disease control" สารที่ดีที่สุด penconazole, myclobutanil, tetraconazole (DMI); (2) perez2017_pab Pérez-Rodríguez A. et al. 2017. Epidemiology and strategies for chemical management of powdery mildew in mango. Pesq. agropec. bras. 52(9):715-723 doi:10.1590/S0100-204X2017000900003 หน้า 716: "Protection periods of 7 and 15 days were assigned to the multisite and to systemic fungicides" (systemic = azoxystrobin, myclobutanil) | แหล่งข้อมูลขัดแย้งกัน (10 กับ 15) เสนอ 10 | 2 | กลาง: งานวิจัยตีพิมพ์ 2 ชิ้น แต่ต่างพืช (มะม่วง อิสราเอล/เม็กซิโก); Reuveni อ่านเฉพาะบทคัดย่อ | (ก); 10 วันคือค่าที่การทดลองพบว่าคุมโรคดีกว่า 14 วัน; ค่า 15 วันของ Pérez-Rodríguez เป็นค่าที่ "กำหนด" ในแผนการทดลอง ไม่ใช่ผลที่วัด |
| powdery_mildew + benomyl (FRAC 1) | ไม่พบค่าเฉพาะ (ถ้าเจ้าของต้องการค่า ใช้ 10 วันแบบสารดูดซึมข้างบน เป็น [ง]) | วัน | ไม่พบแหล่งที่ทดสอบ FRAC 1 กับราแป้งไม้ผลพร้อมระยะห่าง | ไม่พบ | 0 | - | FRAC 1 เสี่ยงดื้อสูง ไม่ควรใช้ซ้ำติดกัน ควรสลับกับกำมะถัน (M 02) [ง จากหลัก FRAC] |
| powdery_mildew + สารสัมผัสหลายตำแหน่ง (sulfur, copper) | 7 (ยืนยันค่าเดิม) | วัน | perez2017_pab หน้า 716 (multisite = sulfur + copper oxychloride 7 วัน) เป็นแหล่งที่ 2 ของค่า 7 วันที่มีอยู่ (nkpt_ext_mango_2565) | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | กลาง: ต่างพืชทั้งคู่ แต่ตรงกัน | Reuveni: ถ้าติดเชื้อแล้ว พ่นกำมะถันหรือน้ำมันร่วมกับสารดูดซึม 2 ครั้งติดกัน ช่วยกดโรค |

---

## หัวข้อ 3 เพลี้ยไฟและไรแดง: ข้อมูลเฉพาะทุเรียน

สรุป: ไม่พบระยะห่างการพ่นเพลี้ยไฟที่ทดสอบบนทุเรียน แต่พบแหล่งที่สองจากไม้ผลในจันทบุรี (เงาะ เพลี้ยไฟชนิดเดียวกัน) ที่ยืนยันค่า 7 วัน ส่วนไรแดงพบแหล่งที่เขียนถึงทุเรียนโดยตรง 2 แหล่ง

| target_id | ค่าที่เสนอ | หน่วย | แหล่ง | สถานะการตรวจสอบ | จำนวนแหล่งที่ยืนยัน | ระดับความน่าเชื่อถือ | หมายเหตุ |
|---|---|---|---|---|---|---|---|
| เพลี้ยไฟ (chili_thrips, Scirtothrips dorsalis) | 7 (คงค่าเดิม เพิ่มแหล่งที่สอง) | วัน | (1) doa_rambutan_thrips_2562 ยุทธนา แสงโชติ, บุษบง มนัสมั่นคง, อิศเรส เทียนทัด. ทดสอบประสิทธิภาพของสารป้องกันกำจัดเพลี้ยไฟพริกในเงาะ. รายงานผลงานเรื่องเต็มการทดลองที่สิ้นสุด กรมวิชาการเกษตร 2562 https://info.doa.go.th/research/pdf/2562/441_2562.pdf PDF หน้า 3 (บรรทัด 85 ใน r441.txt): สวนเงาะ อ.เมือง จันทบุรี ก.พ.-มี.ค. 2561-2562 "จำนวน 3 ครั้ง ทุก 7 วัน" ตรวจหลังพ่น 3, 5, 7 วัน; (2) doa_safe_2566 หน้า 107 (มังคุด) ค่าเดิมในแอป | ยืนยันจากแหล่งที่เปิดอ่าน | 2 (ต่างพืชทั้งคู่ แต่เพลี้ยไฟชนิดเดียวกัน และอยู่จันทบุรี) | กลาง: งานกรมวิชาการเกษตรในจังหวัดใกล้ตราด แต่ไม่ใช่ทุเรียน | (ก); ระยะ 7 วันในงานเงาะเป็นการออกแบบการทดลอง ผลพบว่าหลังพ่นครั้งที่ 2 แล้ว 7 วัน fipronil/emamectin/spinetoram ยังคุมได้ประมาณ 51-80%; ตารางทุเรียน doa_safe_2566 หน้า 94 (บรรทัด 10000-10020) ไม่มีระยะห่าง; เอกสารเตือนภัย DOA 29 เม.ย.-12 พ.ค. 2569 (ทุเรียน) ให้สลับกลุ่ม ไม่ให้ระยะห่าง |
| ไรแดง (african_red_mite) ระยะห่างการพ่นซ้ำ | 5-10 (ขั้นต่ำ 5 จากพืชอื่นเดิม; สูงสุด 10 จากทุเรียน) | วัน | (1) รายงานสถานการณ์ศัตรูพืชระบาด ข้อมูล ณ วันที่ 12 พฤศจิกายน 2568 (ไฟล์บน opsmoac สระแก้ว ไม่ระบุหน่วยงานผู้จัดทำในไฟล์) https://www.opsmoac.go.th/sakaeo-warning-files-472891791195 PDF หน้า 16 (บรรทัด 664-666): ไรแดงแอฟริกันทุเรียน "โพรพาร์ไกด์ (propargite) 30 % WP, อะมิทราซ (amitraz) 20 % EC โดยเลือกใช้สารชนิดใดชนิดหนึ่งพ่น ทุก 7 – 10 วัน"; (2) ค่าเดิม 5 วัน (มะละกอ/ส้ม doa_insect_2562, doa_safe_2566) | แหล่งข้อมูลขัดแย้งกัน (5 กับ 7-10) | 1 (ทุเรียน แหล่งเดียว) + ค่าเดิมจากพืชอื่น | ต่ำ-กลาง: ระบุทุเรียนตรง แต่ผู้จัดทำไม่ชัด (น่าจะเป็นรายงานรวมระดับประเทศ) | (ข?); ข้อขัดแย้งให้เจ้าของตัดสิน: คงขั้นต่ำ 5 (ตามหลักค่าปลอดภัย) และใส่สูงสุด 10 |
| ไรแดง: ระยะที่สารได้ผลบนทุเรียน (ใช้กับ once_per_generation) | propargite ได้ผล 28 วันหลังพ่น 1 ครั้ง | วัน | chomchaj1999_ppc Amnat Chomchajchawarn และคณะ 1999. Evaluation of fenazaquin 20 percent SC for the control of African red mite, Eutetranychus africanus (Tucker) in durian. Proceedings of the Fourth National Plant Protection Conference (Thailand) หน้า 9-12 (บทคัดย่อผ่าน AGRIS https://agris.fao.org/search/es/records/6472456753aa8c8963043947): จันทบุรี 2 แปลง พ่น 1 ครั้ง ตรวจ 1-28 วัน "propargite gave ... 90.6 [% control] at 28 days" และ "resistance to some acaricides were observed in the field" | ยืนยันจากแหล่งที่เปิดอ่าน (บทคัดย่อ) | 1 (แหล่งเดียว) | กลาง: ทุเรียน ภาคตะวันออก แต่งานเก่า (2542) อาจมีการดื้อเพิ่มแล้ว | (ก); 28 วันยาวกว่ารุ่นไร 14 วัน ตามหลัก doa_safe_2566 หน้า 236 สารฆ่าไรที่ได้ผลนานกว่ารุ่นใช้ 1 ครั้งต่อรอบ [ง] สนับสนุนให้ propargite ตั้ง once_per_generation = 1; fenazaquin (21A) ไม่อยู่ในรายการสารของแอป |

---

## หัวข้อ 4 ความยาวรุ่นที่ยังเป็นค่าประมาณ (pest_life_cycle.csv)

ค้นโดย agent ย่อย ผู้ค้นหลักตรวจรายงานแล้ว ค่าที่ได้จากบทคัดย่ออย่างเดียวระบุไว้ในหมายเหตุ
เกณฑ์: ใช้ค่าที่อุณหภูมิใกล้ภาคตะวันออก (ประมาณ 27-30 องศาเซลเซียส) ถ้าแหล่งขัดกันเสนอค่าที่สั้นกว่า (สลับกลุ่มเร็วกว่า)

| target_id | ค่าที่เสนอ | หน่วย | แหล่ง (source_id + URL/ไฟล์ + หน้า/ตาราง) | สถานะการตรวจสอบ | จำนวนแหล่งที่ยืนยัน | ระดับความน่าเชื่อถือ | หมายเหตุ |
|---|---|---|---|---|---|---|---|
| coconut_scale (Aspidiotus destructor) | 35 (ค่าเดิมในแอปถูกต้อง เปลี่ยน is_estimate เป็น 0 ได้) | วัน (เพศเมีย ไข่ถึงเริ่มวางไข่) | ctahr_ckm_adestructor_2007 https://cms.ctahr.hawaii.edu/ckm/Home/Insects-and-Other-Pests/Scales/Aspidiotus-destructor ส่วน life history "34-35 days" (ประมาณ 26 องศา บนกล้ามะพร้าว ฟิจิ อ้าง Taylor 1935); salahuddin2015_pjz Pakistan J. Zool. 47(4):1163-1170 บทคัดย่อ: เพศเมีย 39.5 วัน ที่ 30 องศา บนมะม่วง | แหล่งข้อมูลขัดแย้งกัน (35 กับ 39.5) เสนอ 35 | 2 | สูง: 2 แหล่งอิสระ ค่าใกล้กัน อุณหภูมิใกล้ภาคตะวันออก | (ก) ไม่ได้ทดลองบนทุเรียน; Salahuddin อ่านเฉพาะบทคัดย่อ; ค่า 35.5 จาก UF/IFAS EDIS ถูกคัดออก (ดูท้ายไฟล์) |
| cotton_aphid (Aphis gossypii) | 10 (ลดจาก 14) | วัน (generation time ตารางชีวิต) | kersting1999_jae doi:10.1046/j.1439-0418.1999.00309.x บทคัดย่อ: "Mean generation time ... 10.4 days at 30 degrees C" บนฝ้าย; satar2005_jps doi:10.1007/s10340-005-0082-9 (บนแตงกวา T 6.8 วัน ที่ 32.5 องศา ตัวเลขนี้ยืนยันไม่ได้จากหน้าที่เปิด) | ยืนยันจากแหล่งที่เปิดอ่าน (Kersting) | 1 (แหล่งเดียว ที่ยืนยันตัวเลขได้เต็ม) | กลาง: อ่านเฉพาะบทคัดย่อ ห้องปฏิบัติการตุรกี ต่างพืช | (ก) เพลี้ยอ่อนออกลูกเป็นตัว ไม่มีระยะไข่; ระยะตัวอ่อนเพียง 4.1-4.5 วัน ที่ 30 องศา; ถ้าต้องการค่าระวังมากขึ้นอาจใช้ 7 แต่ 6.8 วันวัดที่ 32.5 องศา ร้อนกว่าภาคตะวันออก [ง] |
| durian_leafhopper (Amrasca durianae) | 14 (คงค่าเดิม แต่ยังเป็นค่าต่างชนิด is_estimate คงเป็น 1) | วัน (ไข่ + ตัวอ่อน ไม่รวมก่อนวางไข่) | seedaungkaew2015_amrasca วารสารวิจัยและส่งเสริมวิชาการเกษตร (ม.แม่โจ้) 31(2) https://li01.tci-thaijo.org/index.php/joacmu/article/view/245770 บทคัดย่อ: ไข่ 6.50 ตัวอ่อน 7.55 วัน แต่ "วงจรชีวิตตั้งแต่ระยะไข่จนพัฒนาเป็นตัวเต็มวัยเท่ากับ 21.95 วัน" (A. biguttula บนมะเขือม่วง 27.8 องศา ไทย); subba2022_entomon doi:10.33307/entomon.v47i4.806 บทคัดย่อ (ตัวอ่อนนานสุด 8.90 วัน บนกระเจี๊ยบ) | แหล่งข้อมูลขัดแย้งกัน (14 กับ 21.95 ในบทความเดียวกัน) เสนอ 14 | 2 (ต่างชนิดทั้งคู่) | ต่ำ-กลาง: ไม่พบข้อมูล A. durianae เลย | (ก) ต่างชนิด ต่างพืช; ค่า 21.95 อาจรวมระยะก่อนวางไข่ [ง] ควรเปิด PDF ฉบับเต็มตรวจ |
| yellow_tussock_moth (Orgyia postica) | ไม่เปลี่ยน (คง 30) | วัน | ไม่พบต้นฉบับที่เปิดได้ (พบตัวเลขไข่ 3.2 + หนอน 18.5 + ดักแด้ 7.2 = 29 วัน จากผลค้นหาเท่านั้น งาน ResearchGate ได้ 403) | จากความจำ ยังไม่ได้ยืนยัน | 0 | ต่ำ | ตัวเลข 29 วันใกล้ค่าเดิม 30 แต่ใช้ไม่ได้จนกว่าจะเปิดต้นฉบับ |
| nettle_caterpillar_setora (Setora fletcheri) | ≥ 57 (เสนอเพิ่มจาก 30 ถ้าเจ้าของยอมรับข้อมูลต่างชนิด) | วัน (หนอน + รังดักแด้ ยังไม่รวมไข่) | kimura1978_jarq Kimura N. 1978. A new nettle caterpillar of oil palm in Sabah, Malaysia. JARQ 12(1):53-54 ตารางที่ 1 หน้า 54 https://www.jircas.go.jp/sites/default/files/publication/jarq/12-1-053-054_0.pdf (Setora nitens บนปาล์มน้ำมัน: หนอน 39.1-42.2 วัน รัง 17.6-39.7 วัน) | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | ต่ำ-กลาง: ต่างชนิด ต่างพืช PDF เป็น OCR | (ก) ข้อสังเกตสำคัญ: หนอนร่านมีรุ่นยาวเกือบ 2 เท่าของ 30 วัน; รุ่นยาวขึ้นแปลว่ารอบสลับกลุ่มสารยาวขึ้น ซึ่ง "ปลอดภัยน้อยกว่า" ในแง่การดื้อยา จึงแนะนำให้คง 30 ไว้ก่อน [ง] |
| leafroller_homona (Homona difficilis) | 35 (หรือคง 30 ถ้าใช้ผลบวกค่าต่ำสุด 6+18+6 = 30) | วัน (วงจรชีวิตเต็ม ค่าล่าง) | redmanking_homona Redman King, C.B. (ราวปี 1934-35 ปีไม่ปรากฏในข้อความที่สกัด) The Tea Tortrix (Homona coffearia) NSF Sri Lanka https://dl.nsf.gov.lk/bitstreams/636380ed-0d35-49ab-ba6e-812abcdd6bea/download หน้า 156-157 (ไข่ 6-11 หนอน 18-37 ดักแด้ 6-7.5 วัน; วงจร 5-10 สัปดาห์) | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | กลาง: ต่างชนิด งานเก่า บนชาที่สูง | (ก) เสนอให้คง 30 (ค่าสั้นกว่า ปลอดภัยกว่า) [ง] |
| leafroller_adoxophyes (Adoxophyes privatana) | 33 (หรือคง 30) | วัน (ไข่ถึงตัวเต็มวัย ไม่รวมก่อนวางไข่ ผลบวก) | minamikawa1953_tea Tea Research Journal 1953(2):36-41 doi:10.5979/cha.1953.2_36 บทคัดย่อ (6.2 + 22 + 5 = 33.2 วัน ที่ 25 องศา บนชา ญี่ปุ่น); naturalis_tortricidae_aprivatana Eurasian Tortricidae database species id 115547 อ้าง Siu-King 1958 (7.2 + 21.6 + 7.7 = 36.5 วัน จีน) | แหล่งข้อมูลขัดแย้งกัน (33.2 กับ 36.5) เสนอ 33 | 2 | กลาง: ชนิดในงานญี่ปุ่นอาจเป็น A. honmai [ง] ต่างพืช | (ก) ค่าทั้งสองมากกว่า 30 จึงแนะนำคง 30 ไว้ [ง] |
| tirathaba_fruit_borer (Tirathaba ruptilinea) | 30 (คงค่าเดิม มีหลักฐานต่างชนิดรองรับ) | วัน (ไข่ถึงตัวเต็มวัย) | zhong2017_fe Florida Entomologist 100(3):578-582 doi:10.1653/024.100.0314 Results/Table 1: "eggs to adults required 43.5 d at 20 °C but was 29.5 d at 36 °C" (T. rufivena บนหมาก); su2019_tmundella http://psasir.upm.edu.my/id/eprint/81222/ บทคัดย่อ (T. mundella 51.6 วัน ที่ 25 องศา อาหารเทียม) | แหล่งข้อมูลขัดแย้งกัน | 2 (ต่างชนิด) | ต่ำ-กลาง: ค่าที่ 28-30 องศาอยู่ในตารางภาพ อ่านไม่ได้ | (ก) ค่าที่ 28-30 องศาน่าจะ 30-35 วัน [ง] |
| durian_longhorn_borer (Batocera rufomaculata) | ประมาณ 130 (ไข่ 14 + หนอน 90 + ดักแด้ 27.5) | วัน | doa_insect_2562 (insect2562.txt) PDF หน้า 43-44: ไข่ 14 วัน หนอน 3-6 เดือน ตัวเต็มวัยอยู่ได้ 4-6 เดือน; mir2018_jer J. Entomol. Res. 42(2):245-254 doi:10.5958/0974-4576.2018.00041.5 บทคัดย่อ (หม่อน แคชเมียร์ วงจร 1 ปี ดักแด้ 27.5 วัน) | แหล่งข้อมูลขัดแย้งกัน (ประมาณ 4 เดือน กับ 1 ปี) | 2 | กลาง: ค่าไทยบนทุเรียนเป็นหลัก | **ไม่แนะนำให้ใช้ค่านี้เป็นรอบสลับกลุ่มสาร** เพราะตัวเต็มวัยวางไข่ต่อเนื่อง 4-6 เดือน หนอนอยู่ใต้เปลือก รุ่นจึงซ้อนกัน; คงเพดาน 30 วันเดิมปลอดภัยกว่า [ง] |
| root_grub_leucopholis (Leucopholis sp.) | ประมาณ 365 (วงจรปีละ 1 รุ่น) | วัน | Prathibha et al. ราวปี 2018 อ้าง Abraham & Mohandas 1988 (L. coneophora บนมะพร้าว อินเดีย) core.ac.uk/download/250067088.pdf ได้ 403 | จากความจำ ยังไม่ได้ยืนยัน | 0 | ต่ำ | ค่าเดิม 30 วันไม่ใช่ความยาวรุ่นจริง แต่ใช้เป็นเพดานรอบสลับกลุ่มได้ [ง] ไม่ควรเปลี่ยนจนกว่าจะยืนยัน |
| durian_seed_borer (Mudaria luteileprosa) | อย่างน้อยประมาณ 86 (10 + 38 + 8 + 30) แปรผันมาก | วัน | doa_insect_2562 PDF หน้า 18 (ผีเสื้อออกถึงไข่ฟักประมาณ 10 วัน หนอนในผล 30-40 วัน ก่อนเข้าดักแด้ 8-10 วัน ดักแด้ 1-9 เดือน) | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | กลาง: ข้อมูลไทยบนทุเรียน แต่ระยะหนอนเป็นค่าคาดคะเนในเอกสาร | ปีละ 1-2 รุ่น; รุ่นยาวกว่า 30 วัน จึงคงเพดาน 30 วันเดิม (ปลอดภัยกว่า) [ง] |
| gold_dust_weevil (Hypomeces squamosus) | ไม่พบ | - | - | ไม่พบ | 0 | - | ชื่อพ้องที่ควรค้นต่อ: H. pulviger; ค่า "6 สัปดาห์" จาก FAO ลาวถูกคัดออก |
| hairy_caterpillar_olene_mendosa, hairy_caterpillar_olene_inclusa | ไม่พบ | - | - | ไม่พบ | 0 | - | มีงานบังกลาเทศ "Biology of Dasychira mendosa" ปรากฏแค่ชื่อเรื่อง เปิดไม่ได้ |
| leaf_beetle_aprosterna, weevil_platytrachelus, flower_caterpillar_autoba, flower_caterpillar_rapala, hairy_caterpillar_suana, leaf_caterpillar_arctornis, looper_athisma, jelly_slug_caterpillar, leaf_caterpillar_erizada, remelana_butterfly, flower_caterpillar_horaga, leaf_caterpillar_daphnusa, hairy_caterpillar_lymantria, leaf_caterpillar_paracrama, leaf_caterpillar_tiruvaca, leafroller_archips | ไม่พบ | - | - | ไม่พบ (Chalcocelis ค้นแล้วไม่พบ ชนิดอื่นค้นไม่ทันในรอบนี้) | 0 | - | คงค่ากลุ่มเดิม (หนอนผีเสื้อ 30 วัน ด้วง 30 วัน) และติดป้าย "ค่าประมาณ" |

ข้อสรุปหัวข้อ 4 [ง]:
- ความยาวรุ่นจริงของหนอนผีเสื้อและด้วงส่วนใหญ่ **ยาวกว่า** 30 วัน ถ้าแอปใช้ rotation_window = ความยาวรุ่น ค่าที่ยาวขึ้นจะทำให้ใช้กลุ่มเดียวกันได้นานขึ้น ซึ่งเสี่ยงดื้อยามากขึ้น ข้อเสนอจึงเป็น "คงเพดาน 30 วัน" สำหรับทุกชนิดที่รุ่นยาวกว่า 30 วัน และใส่ความยาวรุ่นจริงไว้ในช่อง notes เป็นข้อมูลเท่านั้น
- ชนิดที่ควรเปลี่ยนค่าจริง: cotton_aphid 14 เป็น 10 วัน (สั้นลง ปลอดภัยขึ้น) และ coconut_scale เปลี่ยนสถานะเป็นมีแหล่งรองรับ (ค่ายังเป็น 35)

---

## หัวข้อ 5 ความเป็นพิษต่อผึ้งที่ยังไม่ยืนยัน (active_ingredients.csv)

ค้นโดย agent ย่อย ทุกค่าตัวเลขอ่านจากหน้า PPDB/BPDB ที่เปิดจริง (วันที่เข้าถึง 2026-12-11)

เกณฑ์จัดระดับ (ยืนยัน 2 แหล่ง: epa_eco_effects และ ncda_label_pollinator): contact LD50 น้อยกว่า 2 ไมโครกรัมต่อผึ้ง = high, 2 ถึงน้อยกว่า 11 = moderate, ตั้งแต่ 11 ขึ้นไป = low
ข้อควรระวัง: PPDB ใช้เกณฑ์ของตัวเอง (น้อยกว่า 1 High, 1-100 Moderate, มากกว่า 100 Low ตาม ppdb_bg_2026) คำว่า "Moderate" ใน PPDB จึงไม่ตรงกับ EPA ตารางนี้จัดระดับใหม่ตามเกณฑ์ EPA ทุกตัว

เทียบกับกรมวิชาการเกษตร: doa_safe_2566 PDF หน้า 104 (ตารางมะม่วง เพลี้ยจักจั่น) safe2566.txt บรรทัด 11380 lambda-cyhalothrin "มีพิษสูงต่อผึ้ง", 11454 thiamethoxam "มีพิษสูง", 11409 pymetrozine, 11424 buprofezin, 11439 flonicamid "มีพิษน้อย" ตรงกับ PPDB ทั้ง 5 สาร (ผู้ค้นหลักตรวจบรรทัดเหล่านี้ในไฟล์เองแล้ว)
ข้อขัดแย้งในไทยที่พบระหว่างตรวจ: acetamiprid (สถานะเดิม verified = high) หน้า 95 บรรทัด 10200 ตารางทุเรียน "มีพิษร้ายแรงต่อผึ้ง" แต่หน้า 104 บรรทัด 11472 ตารางมะม่วง "มีพิษปานกลางต่อผึ้ง" ให้คง high (เตือนมากกว่า)

| target_id | ค่าที่เสนอ (bee_toxicity) | หน่วย (contact / oral LD50) | แหล่ง (source_id + URL + field) | สถานะการตรวจสอบ | จำนวนแหล่งที่ยืนยัน | ระดับความน่าเชื่อถือ | หมายเหตุ |
|---|---|---|---|---|---|---|---|
| thiamethoxam | high | 0.024 / 0.005 ไมโครกรัมต่อผึ้ง | ppdb_2026 Reports/631.htm field Honeybees contact/oral acute LD50; ncda_traffic_light "Highly toxic"; doa_safe_2566 บรรทัด 11454 | ยืนยันจากแหล่งที่เปิดอ่าน | 3 | สูง | RT25 ประมาณ 48 ชม. (EPA ผ่าน PPDB) ห้ามพ่นช่วงดอกบาน |
| lambda_cyhalothrin | high | 0.038 / 0.91 | ppdb_2026 415.htm; ncda_traffic_light; doa_safe_2566 บรรทัด 11380 | ยืนยันจากแหล่งที่เปิดอ่าน | 3 | สูง | ผสมกับ DMI (FRAC 3) ในถังเพิ่มพิษต่อผึ้ง (ksu_mf3428_2018 ตัวอย่าง propiconazole) |
| deltamethrin | high | 0.0015 / 0.07 | ppdb_2026 205.htm; ncda_traffic_light; epa_rt25 | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | RT25 5-34 ชม. ขึ้นกับอัตรา |
| beta_cyfluthrin | high | 0.012 / 0.05 | ppdb_2026 74.htm; ncda_traffic_light (cyfluthrin สารแม่); epa_rt25 (cyfluthrin มากกว่า 240 ชม.) | ยืนยันจากแหล่งที่เปิดอ่าน | 2 (แหล่งที่ 2 เป็น cyfluthrin) | สูง-กลาง | พิษตกค้างนาน |
| carbaryl | high | 0.14 / มากกว่า 0.21 | ppdb_2026 115.htm; ncda_traffic_light; epa_rt25 (มากกว่า 42 ชม.) | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | ค่าในหมายเหตุ PPDB 0.00011 ถูกคัดออก |
| carbosulfan | high | 0.18 / 1.04 | ppdb_2026 121.htm | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | กลาง | สถานะทะเบียนในไทยต้องตรวจกับกรมวิชาการเกษตร |
| diazinon | high | 0.13 / 0.09 | ppdb_2026 212.htm; ncda_traffic_light; epa_rt25 | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | RT25 ประมาณ 42 ชม. |
| malathion | high | 0.16 / 0.40 | ppdb_2026 421.htm; ncda_traffic_light; epa_rt25 | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | สูตร ULV ตกค้างนาน (RT25 154 ชม.) |
| chlorpyrifos | high | 0.068 / 0.15 | ppdb_2026 154.htm; ncda_traffic_light; epa_rt25 | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | **ห้ามใช้ในไทยแล้ว** เก็บไว้อ้างอิงเท่านั้น |
| fipronil | high | 0.0059 / 0.00417 | ppdb_2026 316.htm; npic_fipronil_2009 "highly toxic to honeybees by contact and ingestion" | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | พิษทางปากสูงที่สุดในรายการ |
| flonicamid | low | มากกว่า 100 / มากกว่า 60.5 | ppdb_2026 321.htm; ncda_traffic_light; doa_safe_2566 บรรทัด 11439 | ยืนยันจากแหล่งที่เปิดอ่าน | 3 | สูง | - |
| buprofezin | low | มากกว่า 200 / มากกว่า 163.5 | ppdb_2026 100.htm; ncda_traffic_light; doa_safe_2566 บรรทัด 11424 | ยืนยันจากแหล่งที่เปิดอ่าน | 3 | สูง | - |
| pymetrozine | low | มากกว่า 100 / มากกว่า 62.7 | ppdb_2026 562.htm; ncda_traffic_light; doa_safe_2566 บรรทัด 11409 | ยืนยันจากแหล่งที่เปิดอ่าน | 3 | สูง | - |
| petroleum_oil | low | มากกว่า 96.5 ถึง 244 (แล้วแต่ CAS) | ppdb_2026 1376, 878, 965.htm (paraffin oil); ncda_traffic_light "Mineral oil" | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | กลาง: ค่าต่างตาม CAS บาง CAS ไม่มีค่า | ต้องดู CAS บนฉลาก |
| propargite | low | 47.9 / มากกว่า 100 | ppdb_2026 547.htm; ncda_traffic_light | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | - |
| amitraz | low | 50 / ไม่พบ | ppdb_2026 30.htm (ข้อมูลระดับ L3); ncda_traffic_light; epa_rt25 0 ชม. | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | กลาง | - |
| hexythiazox | low | มากกว่า 200 / มากกว่า 112 | ppdb_2026 385.htm; ncda_traffic_light | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | - |
| metalaxyl | low | 200 / 269 | ppdb_2026 444.htm; ncda_traffic_light | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | - |
| fosetyl_aluminium | low | มากกว่า 100 / มากกว่า 108.5 | ppdb_2026 363.htm; ncda_traffic_light | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | - |
| phosphonic_acid | low | ไม่พบ / มากกว่า 145 (potassium phosphonates) | ppdb_2026 1738.htm | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | กลาง | ไม่มีค่าทางสัมผัส |
| copper_oxychloride | low | 44.3 / 12.1 | ppdb_2026 177.htm; epa_copper_red_2006 + epa_copper_facts_2008 "practically nontoxic"; ncda_traffic_light | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง-กลาง | ค่าทางปากใกล้ขอบ 11 |
| copper_hydroxide | low | มากกว่า 44.46 / 49.0 | ppdb_2026 175.htm; epa_copper_red_2006 | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | กลาง | EPA พูดถึงทองแดงรวม |
| cuprous_oxide | low | มากกว่า 22.0 / มากกว่า 116 | ppdb_2026 176.htm; ncda_traffic_light; epa_copper_red_2006 | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | - |
| sulfur | low | มากกว่า 100 / มากกว่า 106.8 | ppdb_2026 605.htm; epa_sulfur_red_1991 "practically non-toxic" | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | - |
| mancozeb | low | มากกว่า 85.3 / มากกว่า 110 | ppdb_2026 424.htm; ncda_traffic_light | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | - |
| carbendazim | low | มากกว่า 50 / มากกว่า 100 | ppdb_2026 116.htm; ncda_traffic_light | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | - |
| benomyl | moderate | 10 / ไม่พบ | ppdb_2026 66.htm (ระดับ F3); ncda_traffic_light "Moderately toxic" | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | กลาง | สถานะทะเบียนในไทยต้องตรวจ |
| hexaconazole | low | มากกว่า 100 / มากกว่า 100 | ppdb_2026 382.htm (ระดับ K3/L3) | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | กลาง-ต่ำ | DMI: ห้ามผสมถังกับไพรีทรอยด์/นีโอนิโคตินอยด์ช่วงดอก [ง จากกลุ่มสาร] |
| tebuconazole | low | มากกว่า 200 / มากกว่า 83.05 | ppdb_2026 610.htm | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | กลาง | DMI: เตือนผสมถังเหมือนข้างบน |
| flutriafol | moderate (เผื่อไว้ก่อน) | มากกว่า 50 / มากกว่า 2.0 | ppdb_2026 353.htm (มีธง R10 "contact or oral bee toxicity =< 2 μg") | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | ต่ำ-กลาง | ดูเฉพาะ contact จะเป็น low แต่ PPDB ติดธงพิษสูง จึงเสนอระดับที่เตือนมากกว่า |
| prochloraz | low | 141.3 / มากกว่า 101 | ppdb_2026 536.htm | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | กลาง | DMI: เตือนผสมถัง |
| azoxystrobin | low | มากกว่า 200 / มากกว่า 25 | ppdb_2026 54.htm; ncda_traffic_light | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | - |
| trifloxystrobin | low | มากกว่า 200 / มากกว่า 200 | ppdb_2026 664.htm; ncda_traffic_light | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | สูง | - |
| pyraclostrobin | low | มากกว่า 100 / มากกว่า 110 | ppdb_2026 564.htm; ncda_traffic_light (อนุมานหมวดจากตำแหน่งในตาราง) | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | กลาง-สูง | - |
| pyrazophos | high (เผื่อไว้ก่อน) | มากกว่า 0.25 / ไม่พบ | ppdb_2026 566.htm (ระดับ L3 ธง R10) | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | ต่ำ | ค่าเป็นขอบล่างเท่านั้น ถือว่าพิษสูงไว้ก่อน; ไม่ได้รับอนุญาตใน EU สถานะไทยต้องตรวจ |
| penthiopyrad | low | มากกว่า 500 / มากกว่า 500 | ppdb_2026 1210.htm | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | กลาง | - |
| trichoderma_spp | low | หน่วย CFU ต่างตามสายพันธุ์ (เช่น T25 มากกว่า 100 ไมโครกรัม ในรูปผลิตภัณฑ์) | bpdb_2026 2524, 2043, 2036, 2041, 2044, 2035.htm; epa_trichoderma_2007 "not expected to harm honey bees" | ยืนยันจากแหล่งที่เปิดอ่าน | 2 | กลาง | ต้องดูสายพันธุ์บนฉลาก |
| bacillus_subtilis | low | ต่างตามสายพันธุ์ (GB03 มากกว่า 100) | bpdb_2026 2474, 56, 3220.htm | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | กลาง-ต่ำ | ต้องดูสายพันธุ์บนฉลาก |
| luminous_mushroom | ไม่พบ | - | ไม่ได้ค้น (ชนิดไม่ระบุในแหล่ง) | ไม่พบ | 0 | - | - |

---

## หัวข้อ 6 เพลี้ยจักจั่นฝอย: ระยะห่างแยกตามกลุ่มสาร (เก็บไว้ใช้รุ่น 2)

หลักที่ใช้: ระยะห่าง = ระยะที่สารยังได้ผล ("ประสิทธิภาพการป้องกันกำจัด ... นาน X วัน") ตามหลักการออกแบบรอบหมุนเวียนใน doa_safe_2566 หน้า 234-236 (หลักเดียวกับที่แอปใช้อยู่) ค่าของทุเรียนมาจากตาราง Amrasca durianae โดยตรง ค่ามะม่วงเป็นเพลี้ยจักจั่นต่างชนิด (Idioscopus spp.) ใช้เทียบเท่านั้น
ผู้ค้นหลักตรวจบรรทัดในไฟล์ data/_build/source_text/safe2566.txt เองทุกแถว

| target_id | ค่าที่เสนอ | หน่วย | แหล่ง | สถานะการตรวจสอบ | จำนวนแหล่งที่ยืนยัน | ระดับความน่าเชื่อถือ | หมายเหตุ |
|---|---|---|---|---|---|---|---|
| เพลี้ยจักจั่น + flonicamid (IRAC 29) | 14 | วัน | doa_safe_2566 PDF หน้า 94 บรรทัด 10035-10047 (ทุเรียน "69-97% นาน 14 วัน"); เทียบ หน้า 104 บรรทัด 11430-11442 (มะม่วง "นาน 10 วัน") | แหล่งข้อมูลขัดแย้งกัน (ทุเรียน 14 กับ มะม่วง 10) | 1 สำหรับทุเรียน | กลาง-สูง: เอกสารกรมฯ ตรงชนิด | เสนอใช้ 14 ตามทุเรียน (ตรงชนิดศัตรูพืช); ถ้าต้องการค่าปลอดภัยที่สุดใช้ 10 [ง] |
| เพลี้ยจักจั่น + buprofezin (IRAC 16) | 10 | วัน | doa_safe_2566 หน้า 94 บรรทัด 10049-10060 ("56-95% นาน 10 วัน"); มะม่วง หน้า 104 บรรทัด 11415-11427 ("นาน 14 วัน") | แหล่งข้อมูลขัดแย้งกัน (10 กับ 14) | 1 สำหรับทุเรียน | กลาง-สูง | เสนอ 10 (ทุเรียน และสั้นกว่า) |
| เพลี้ยจักจั่น + pymetrozine (IRAC 9B) | 10 | วัน | doa_safe_2566 หน้า 94 บรรทัด 10062-10073 ("นาน 10 วัน"); มะม่วง หน้า 104 บรรทัด 11400-11412 ("นาน 14 วัน") | แหล่งข้อมูลขัดแย้งกัน (10 กับ 14) | 1 สำหรับทุเรียน | กลาง-สูง | เสนอ 10 |
| เพลี้ยจักจั่น + clothianidin (IRAC 4A) | 7 | วัน | doa_safe_2566 หน้า 94 บรรทัด 10076-10088 ("92% นาน 7 วัน") | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | กลาง-สูง | 4A พิษร้ายแรงต่อผึ้ง ห้ามช่วงดอกบาน |
| เพลี้ยจักจั่น + thiamethoxam/lambda-cyhalothrin (4A/3A สูตรผสม) | 7 | วัน | doa_safe_2566 หน้า 95 บรรทัด 10115-10133 ("60-90% นาน 7 วัน") | ยืนยันจากแหล่งที่เปิดอ่าน | 1 (แหล่งเดียว) | กลาง-สูง | สูตรผสม 2 กลุ่ม นับเป็นการใช้ทั้ง 4A และ 3A ในรอบหมุนเวียน [ง] |
| เพลี้ยจักจั่น + imidacloprid / dinotefuran (4A) และ lambda-cyhalothrin เดี่ยว (3A) | ไม่มีค่าทุเรียน (มะม่วง 14) | วัน | doa_safe_2566 หน้า 104 บรรทัด 11354-11397 (มะม่วงเท่านั้น) | ยืนยันจากแหล่งที่เปิดอ่าน (ต่างชนิด) | 1 | ต่ำ-กลาง: ต่างชนิดศัตรูพืชและพืช | ถ้าต้องใช้ ให้ใช้ 7 วันตามค่า 4A/3A ของทุเรียนข้างบน (สั้นกว่า) [ง] |
| เพลี้ยจักจั่น + thiamethoxam เดี่ยว (4A) | ไม่มีค่าทุเรียน (มะม่วง 10) | วัน | doa_safe_2566 หน้า 104 บรรทัด 11445-11457 | ยืนยันจากแหล่งที่เปิดอ่าน (ต่างชนิด) | 1 | ต่ำ-กลาง | เสนอ 7 ตามกลุ่ม 4A ทุเรียน [ง] |

---

## ข้อขัดแย้งที่เจ้าของต้องตัดสินใจ

1. ไรแดงทุเรียน: ระยะพ่นซ้ำ 5 วัน (พืชอื่น เดิม) กับ 7-10 วัน (รายงานสถานการณ์ที่ระบุทุเรียน ผู้จัดทำไม่ชัด) ข้อเสนอ: min 5 max 10
2. ราแป้ง สารดูดซึม: 10 วัน (Reuveni 2018 ผลทดลอง) กับ 15 วัน (Pérez-Rodríguez 2017 ค่ากำหนด) ข้อเสนอ: 10
3. ความยาวรุ่นหนอนผีเสื้อ/ด้วงที่หาค่าจริงได้ยาวกว่า 30 วัน (หนอนร่าน 57 ขึ้นไป, ด้วงหนวดยาวประมาณ 130, หนอนด้วงราก ประมาณ 1 ปี, หนอนเจาะเมล็ด 86 ขึ้นไป) ข้อเสนอ: คง rotation_window 30 วันไว้ (ปลอดภัยกว่าเรื่องดื้อยา) และใส่ค่าจริงไว้ใน notes
4. cotton_aphid: เปลี่ยน 14 เป็น 10 วันหรือไม่ (ข้อเสนอ: เปลี่ยน เพราะมีแหล่งตีพิมพ์และสั้นกว่า)
5. เพลี้ยจักจั่น flonicamid: ทุเรียน 14 กับ มะม่วง 10 (ข้อเสนอ: 14 ตามทุเรียน หรือ 10 ถ้าเน้นปลอดภัยที่สุด)
6. ค่าระยะห่างโรคจากพืชอื่น (ใบจุดโฟมอปซิส 7-10, จุดสาหร่าย 7-28, ราดำ 14, กิ่งแห้ง 7-10): ใส่เป็นค่าเริ่มต้นแบบ "ค่าประมาณ" หรือคง user_setting
7. flutriafol และ pyrazophos: ค่า contact ไม่พอจัดระดับ เสนอระดับที่เตือนมากกว่า (moderate, high) ยอมรับหรือไม่
8. acetamiprid: กรมวิชาการเกษตรเองเขียนต่างกัน (หน้า 95 "ร้ายแรง" หน้า 104 "ปานกลาง") ข้อเสนอ: คง high

---

## รายการแหล่งใหม่ที่ต้องเพิ่มใน data/sources.csv

รูปแบบ: id | author_or_org | year | title | publisher | doi_or_url | accessed_date (ทุกแหล่งเข้าถึง 2026-12-11)

หัวข้อ 1-3, 6 (ผู้ค้นหลักเปิดอ่านเอง):
- vn_ppd_tbkt_2021 | Nguyễn Văn Liêm, Lê Đình Thao, Lê Thu Hiền และคณะ (Cục Bảo vệ thực vật) | 2021 | Quy trình quản lý tổng hợp bệnh héo ngọn, chết cây và một số sinh vật gây hại chính trên cây sầu riêng tại tỉnh Đắk Lắk (TBKT 01-114:2021/BVTV) | Cục Bảo vệ thực vật, Bộ NN&PTNT เวียดนาม | https://ppd.gov.vn/FileUpload/Documents/P.%20Ke%20hoach/TBKT/21.12.25_%20Quy%20tr%C3%ACnh%20QLSB%20sau%20rieng-revised%203.pdf
- doa_ew_rayong_2569a | คณะทำงานพยากรณ์และเตือนภัยศัตรูพืช กรมวิชาการเกษตร | 2569 | เตือนภัยการเกษตร ช่วงวันที่ 29 เมษายน - 12 พฤษภาคม 2569 | สำนักงานเกษตรและสหกรณ์จังหวัดระยอง (opsmoac.go.th) | https://www.opsmoac.go.th/rayong-warning-files-481191791083
- doa_ew_chonburi_2569 | คณะทำงานพยากรณ์และเตือนภัยศัตรูพืช กรมวิชาการเกษตร | 2569 | เตือนภัยการเกษตร ช่วงวันที่ 10-23 มิถุนายน 2569 | สำนักงานเกษตรและสหกรณ์จังหวัดชลบุรี (opsmoac.go.th) | https://www.opsmoac.go.th/chonburi-warning-files-481391791915
- pest_situation_2568_11 | ไม่ระบุผู้จัดทำในไฟล์ | 2568 | สถานการณ์ศัตรูพืชระบาด ข้อมูล ณ วันที่ 12 พฤศจิกายน 2568 | สำนักงานเกษตรและสหกรณ์จังหวัดสระแก้ว (opsmoac.go.th) | https://www.opsmoac.go.th/sakaeo-warning-files-472891791195
- ir4_algal_2019 | Vea, E.; Palmer, C. (IR-4 Environmental Horticulture Program) | 2019 | Algal Leaf Spot Efficacy & Literature Review: Cephaleuros virescens | IR-4 Project, NC State University | https://ir4.cals.ncsu.edu/ehc/RegSupport/ResearchSummary/AlgalLeafSpotEfficacySummary2019.pdf
- ufifas_pp344_2018 | Phillips, D.; Flor, N. C.; Harmon, P. F. | 2018 | Algal Stem Blotch in Southern Highbush Blueberry in Florida (PP344) | UF/IFAS Extension EDIS | https://doi.org/10.32473/edis-pp344-2018
- reuveni2018_cropprot | Reuveni, M.; Gur, L.; Farber, A. | 2018 | Development of improved disease management for powdery mildew on mango trees in Israel | Crop Protection (Elsevier) | https://doi.org/10.1016/j.cropro.2017.07.017 (อ่านบทคัดย่อผ่าน https://agris.fao.org/search/en/records/65e00f594c5aef494fe7d8d4)
- perez2017_pab | Pérez-Rodríguez, A.; Monteón-Ojeda, A.; Mora-Aguilera, J. A.; Hernández-Castro, E. | 2017 | Epidemiology and strategies for chemical management of powdery mildew in mango | Pesquisa Agropecuária Brasileira 52(9):715-723 | https://doi.org/10.1590/S0100-204X2017000900003
- doa_rambutan_thrips_2562 | ยุทธนา แสงโชติ, บุษบง มนัสมั่นคง, อิศเรส เทียนทัด (สำนักวิจัยพัฒนาการอารักขาพืช) | 2562 | ทดสอบประสิทธิภาพของสารป้องกันกำจัดเพลี้ยไฟพริกในเงาะ (รายงานผลงานเรื่องเต็มการทดลองที่สิ้นสุด) | กรมวิชาการเกษตร | https://info.doa.go.th/research/pdf/2562/441_2562.pdf
- chomchaj1999_ppc | Amnat Chomchajchawarn, Kittiphum Guywipakbanyai, Singhadej Techanaparuks, Veerayut Jirapanich, Sayomchai Singhara Na Ayuthaya | 1999 | Evaluation of fenazaquin 20 percent SC for the control of African red mite, Eutetranychus africanus (Tucker) in durian | Proceedings of the Fourth National Plant Protection Conference, Thailand Plant Protection Association หน้า 9-12 | https://agris.fao.org/search/es/records/6472456753aa8c8963043947

หัวข้อ 4 (agent ย่อยเปิดอ่าน):
- ctahr_ckm_adestructor_2007 | Kessing, J. L. M.; Mau, R. F. L. (ปรับปรุงโดย Diez, J. M.) | 2007 | Aspidiotus destructor (Crop Knowledge Master) | University of Hawaii CTAHR | https://cms.ctahr.hawaii.edu/ckm/Home/Insects-and-Other-Pests/Scales/Aspidiotus-destructor
- salahuddin2015_pjz | Salahuddin; Rahman, H.; Khan, I.; Daud, M. K.; Mamoon-ur-Rashid, M. | 2015 | Biology of coconut scale, Aspidiotus destructor ... on mango under laboratory and greenhouse conditions | Pakistan Journal of Zoology 47(4):1163-1170 | (บทคัดย่อ) ecc.isc.ac/showJournal/9277/82241/1080286
- kersting1999_jae | Kersting, U.; Satar, S.; Uygun, N. | 1999 | Effect of temperature on development rate and fecundity of apterous Aphis gossypii reared on Gossypium hirsutum | Journal of Applied Entomology 123(1):23-27 | https://doi.org/10.1046/j.1439-0418.1999.00309.x
- satar2005_jps | Satar, S.; Kersting, U.; Uygun, N. | 2005 | Effect of temperature on development and fecundity of Aphis gossypii on cucumber | Journal of Pest Science 78(3):133-137 | https://doi.org/10.1007/s10340-005-0082-9 (ยืนยันตัวเลขไม่ได้)
- seedaungkaew2015_amrasca | จักรพงศ์ สีดวงแก้ว และคณะ | 2558 | ชีววิทยาของเพลี้ยจักจั่นฝ้ายและประสิทธิภาพของสารฆ่าแมลงสำหรับการควบคุมในมะเขือม่วง | วารสารวิจัยและส่งเสริมวิชาการเกษตร 31(2) | https://li01.tci-thaijo.org/index.php/joacmu/article/view/245770
- subba2022_entomon | Subba, B.; Chaudhuri, N.; Senapati, S. K. | 2022 | Growth and development of Amrasca biguttula biguttula on okra | ENTOMON 47(4):477-482 | https://doi.org/10.33307/entomon.v47i4.806
- kimura1978_jarq | Kimura, N. | 1978 | A new nettle caterpillar of oil palm in Sabah, Malaysia | JARQ 12(1):53-54 | https://www.jircas.go.jp/sites/default/files/publication/jarq/12-1-053-054_0.pdf
- redmanking_homona | Redman King, C. B. | ไม่ทราบปี (ราว 1934-35) | The Tea Tortrix (Homona coffearia Nietn.) | NSF Sri Lanka Digital Library | https://dl.nsf.gov.lk/bitstreams/636380ed-0d35-49ab-ba6e-812abcdd6bea/download
- minamikawa1953_tea | Minamikawa, J. | 1953 | Biological Notes on the Tea Small Tortrix (Adoxophyes privatana) Part 2 | Tea Research Journal 1953(2):36-41 | https://doi.org/10.5979/cha.1953.2_36
- naturalis_tortricidae_aprivatana | Naturalis Biodiversity Center | ไม่ระบุ | Eurasian Tortricidae database: Adoxophyes privatana (id 115547) | Naturalis | (หน้า species id 115547)
- zhong2017_fe | Zhong, B.; Lv, C.; Qin, W. | 2017 | Effect of temperature on the population growth of Tirathaba rufivena on Areca catechu | Florida Entomologist 100(3):578-582 | https://doi.org/10.1653/024.100.0314
- su2019_tmundella | Su, C. M. และคณะ | 2019 | Life cycle of oil palm bunch moth, Tirathaba mundella, on artificial diet | Universiti Putra Malaysia (ระเบียน PSAS IR) | http://psasir.upm.edu.my/id/eprint/81222/
- mir2018_jer | Mir, A. H. | 2018 | Bionomics of Batocera rufomaculata in mulberry farms of Jammu and Kashmir | Journal of Entomological Research 42(2):245-254 | https://doi.org/10.5958/0974-4576.2018.00041.5

หัวข้อ 5 (agent ย่อยเปิดอ่าน):
- ppdb_2026 | University of Hertfordshire AERU | 2026 | PPDB: Pesticide Properties DataBase (รายงานรายสาร) | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/<เลข>.htm (เลขหน้าที่ใช้อยู่ในตารางหัวข้อ 5)
- ppdb_bg_2026 | University of Hertfordshire AERU | 2026 | PPDB Background and Support information | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/ppdb/en/docs/Background_and_Support.pdf
- bpdb_2026 | University of Hertfordshire AERU | 2026 | BPDB: Bio-Pesticides DataBase | University of Hertfordshire | https://sitem.herts.ac.uk/aeru/bpdb/Reports/<เลข>.htm
- epa_eco_effects | US EPA | ไม่ระบุ | Technical Overview of Ecological Risk Assessment: Ecological Effects Characterization | US EPA | https://www.epa.gov/pesticide-science-and-assessing-pesticide-risks/technical-overview-ecological-risk-assessment-0
- ncda_label_pollinator | NCDA&CS | ไม่ระบุ | Protecting Pollinators through the Pesticide Label | North Carolina Dept. of Agriculture & Consumer Services | https://ncagr.gov/divisions/structural-pest-control-and-pesticides/pollinator/protecting-pollinators-through-the-pesticide-label-pdf/open
- ncda_traffic_light | NCDA&CS Structural Pest Control and Pesticides Division | ไม่ระบุ | Pesticide Toxicity to Bees "Traffic Light" | NCDA&CS | https://ncagr.gov/divisions/structural-pest-control-and-pesticides/pesticide/pollinator/traffic-light-pesticide-toxicity-to-bees-pdf/open
- epa_rt25 | US EPA | ไม่ระบุ | Residual Time to 25% Bee Mortality (RT25) Data | US EPA | https://epa.gov/pollinator-protection/residual-time-25-bee-mortality-rt25-data
- epa_sulfur_red_1991 | US EPA | 1991 | R.E.D. Facts: Sulfur (EPA 738-F-91-110) | US EPA | https://archive.epa.gov/pesticides/reregistration/web/pdf/0031fact.pdf
- epa_copper_red_2006 | US EPA | 2006 | Reregistration Eligibility Decision for Coppers (EPA 738-R-06-020) | US EPA | https://archive.epa.gov/pesticides/reregistration/web/pdf/copper_red.pdf
- epa_copper_facts_2008 | US EPA | 2008 | Copper Facts (EPA 738-F-06-014) | US EPA | https://archive.epa.gov/pesticides/reregistration/web/pdf/copper_red_fs.pdf
- epa_trichoderma_2007 | US EPA | 2007 | Trichoderma Species Summary Document, Registration Review | US EPA | https://archive.epa.gov/oppsrrd1/registration_review/web/pdf/trichoderma_summary.pdf
- npic_fipronil_2009 | Jackson, D.; Cornell, C. B.; Luukinen, B.; Buhl, K.; Stone, D. | 2009 | Fipronil Technical Fact Sheet | National Pesticide Information Center, Oregon State University | https://www.npic.orst.edu/factsheets/archive/fiptech.html
- ksu_mf3428_2018 | Cloyd, R. | 2018 | Pesticides and Bees (MF3428) | Kansas State University Research and Extension | https://bookstore.ksre.ksu.edu/pubs/MF3428.pdf

---

## ค่าที่ถูกคัดออก

| ค่า | ที่มา | เหตุผลที่คัดออก |
|---|---|---|
| ราผลเน่า/รากเน่า "ทุก 7-10 วัน" ที่ผลค้นหาโยงกับราสีชมพู | ข่าวสด เทคโนโลยีชาวบ้าน และเอกสารเตือนภัยหลายฉบับ | เป็นคำแนะนำโรคผลเน่า (เมทาแลกซิล/ฟอสอีทิล) ไม่ใช่ราสีชมพู และสื่อข่าวไม่ใช่แหล่งหลัก |
| ไตรอะโซล "ทุก 15-30 วัน" ในยางพารา | thaipr.net | ข่าวประชาสัมพันธ์ เป็นโรคใบร่วงยางพารา ไม่ใช่ราสีชมพู |
| คอปเปอร์ 7-10 วัน 2-3 ครั้ง | เอกสารเตือนภัย DOA 27 พ.ค.-9 มิ.ย. 2569 (opsmoac ระยอง) | เป็นโรคแคงเกอร์ (แบคทีเรีย) ในพืชตระกูลส้ม ไม่ใช่จุดสาหร่าย |
| ค่าที่อ้างว่ามาจาก UF/IFAS citrus algal spot (Dewdney) | journals.flvc.org, crec.ifas.ufl.edu | เปิดไม่ได้ (403/404) |
| ระยะพ่น 14 วัน "ตามที่ชาวสวนอิสราเอลทำ" สำหรับราแป้ง | Reuveni 2018 | งานเดียวกันแสดงว่า 10 วันดีกว่า จึงใช้ 10 |
| ไรแดง สารต่าง ๆ ได้ผล 7-21 วันในมะละกอ และการทดลองส้มพิจิตร | รายงานกรมวิชาการเกษตร 2141.1.9/2141.1.10 | ต่างพืช และแปลงส้มมีฝนตกรบกวนผลที่ 14 และ 21 วัน (ตามที่รายงานเขียนเอง) |
| เพลี้ยไฟมังคุด ขลุง จันทบุรี (doa research aid=2665) | doa.go.th | อ่านได้แค่ชื่อและบทคัดย่อจากผลค้นหา ไม่ได้เปิดฉบับเต็ม |
| ข้อมูลเตือนภัยรายพืชจากระบบ at.doa.go.th/ew | กรมวิชาการเกษตร | ระบบเป็นแอปที่ดึงข้อมูลผ่าน API การเรียก API อัตโนมัติถูกระบบสิทธิ์ปฏิเสธ จึงไม่ได้ค้นต่อ (แหล่งที่น่าค้นต่อด้วยมือ) |
| Coconut scale 35.5 วัน | UF/IFAS EDIS IN1084 | เปิดหน้าไม่ได้ และขัดกับบทคัดย่อต้นฉบับ (39.5) |
| Coconut scale 50.5-53.5 วัน | Salahuddin 2015 (25 องศา โรงเรือน) | อุณหภูมิต่ำกว่าภาคตะวันออก |
| Aphis gossypii จาก Xia et al. 1999 | PDF ที่ดาวน์โหลด | ไฟล์เป็นบทความเรื่องด้วงเต่าคนละเรื่อง; doubling time 1.8 วันไม่ใช่ความยาวรุ่น |
| เพลี้ยไก่แจ้ 19 วัน ใช้แทนเพลี้ยจักจั่น | pertanika_psyllid_1987 | คนละวงศ์ |
| Orgyia leucostigma, O. vetusta | หลายแหล่ง | ชนิดเขตอบอุ่น |
| Tirathaba ประมาณ 30 วัน (ไข่ 4 หนอน 16 ดักแด้ 10), T. fructivora 25 วัน | บทความทบทวนในผลค้นหา | ไม่ได้เปิดต้นฉบับ |
| degree-day ของ T. rufivena 1,429 องศา-วัน | Zhong 2017 | คำนวณกลับไม่สอดคล้องกับจำนวนวันในบทความเดียวกัน |
| Batocera หนอน 6 เดือน ดักแด้ 19-36 วัน | เอกสารประกอบการสอน eagri | ไม่ใช่แหล่งหลัก |
| Hypomeces "6 สัปดาห์" | รายงาน FAO ลาว | ข้อความปนกับแมลงชนิดอื่น |
| Orgyia postica 29 วัน, Leucopholis 1 ปี | ResearchGate, core.ac.uk | เปิดต้นฉบับไม่ได้ (403) จึงอยู่ในตารางเป็น "จากความจำ ยังไม่ได้ยืนยัน" ไม่ใช่ค่าที่เสนอให้ใช้ |
| carbaryl contact LD50 0.00011 ไมโครกรัมต่อผึ้ง | หมายเหตุใน PPDB | ต่างจากค่าหลัก 0.14 ราว 1,000 เท่า น่าจะผิดหน่วย ระดับยังเป็น high อยู่ดี |
| ค่า RT25 และชื่อการค้าในตาราง NCDA Traffic Light | NCDA&CS | คอลัมน์เลื่อนตอนแปลง PDF ใช้เฉพาะระดับพิษ |
| B. subtilis RTI477 contact "10 (CFU/mL)" | BPDB | หน่วยและตัวเลขไม่สมเหตุสมผลกับการทดสอบ LD50 |
| คำจัดระดับ Moderate/Low ของ PPDB | PPDB | เกณฑ์ต่างจาก EPA จึงจัดระดับใหม่จากตัวเลข |
| B. subtilis QST 713 "whole hive study required" | ข้อความในผลค้นหา EPA BRAD | เปิดเอกสารจริงไม่ได้ |
| PNW 591, UC IPM bee precaution, Minnesota MDA, UF EDIS PI271 | หลายแหล่ง | เปิดไม่ได้ (403/410/connection refused) |

## ข้อจำกัดของรายงานนี้

- ค่าระยะห่างโรคในหัวข้อ 1 ทั้งหมดมาจากพืชอื่นหรือโรคใกล้เคียง ไม่มีค่าใดทดสอบบนทุเรียนในไทย
- หลายค่าในหัวข้อ 4 อ่านจากบทคัดย่อ ไม่ได้เปิดตารางฉบับเต็ม (ระบุไว้ในแถว)
- สถานะทะเบียนในไทยของ benomyl, carbosulfan, pyrazophos ต้องตรวจกับกรมวิชาการเกษตร (doa_ard_reg_db_2569) ก่อนใส่ในโปรแกรมพ่น; chlorpyrifos ห้ามใช้แล้ว
- รหัส IRAC/FRAC ในรายงานนี้อ้างตามที่แอปใช้อยู่ (irac_moa_v11_5_2026, frac_code_list_2026) ไม่ได้ตรวจซ้ำในรอบนี้
