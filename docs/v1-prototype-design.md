# แบบต้นแบบรุ่นแรก (v1) แอปบันทึกการพ่นยาสวนทุเรียนของลุง

- ผู้เขียน: dev วันที่ 9 ธันวาคม 2569 (2026-12-09)
- สถานะ: แก้ตามคำตัดสินเจ้าของ 9 ธ.ค. 2569 และ 11 ธ.ค. 2569 ถึง Q35 และ Q42 (หัวข้อ 7.1) ยังไม่มีโค้ดแอป (เครื่องของ dev ยังไม่มี Flutter และ Android SDK ดูหัวข้อ 5)
- **แบบหลักของหน้าจอ: docs/mockup/v1-mockup-compact.html** (คำตัดสิน Q12 แทน v1-mockup.html) ถ้าคำในเอกสารนี้ไม่ตรงกับ mockup ให้ยึด mockup ภาพจอแบบตัวอักษรในหัวข้อ 3 ที่เขียนก่อน Q12 ใช้ดูเนื้อหาเท่านั้น การจัดวางให้ดู mockup ส่วนคำว่า "ลุง" "ขวด" "ยา" ในเนื้อความของเอกสารเป็นคำอธิบายของ dev ไม่ใช่คำบนจอ
- แผนภาพการใช้งานและแผนผังหน้าจอ: docs/v1-flow-and-screens.md
- กำหนดส่งต้นแบบ (คำตัดสิน Q31, 11 ธ.ค. 2569 ทางเลือก ค): **รอบ 1 วันที่ 9 มกราคม 2570** (วงจรก่อนพ่น) และ **รอบ 2 วันที่ 25 มกราคม 2570** (ส่วนที่เหลือ) ตารางในหัวข้อ 5 และ 8
- เอกสารนี้แทนส่วนที่ขัดกับข้อตกลงใน docs/spray-log-app-design.md (แบบเก่า) ได้แก่ (1) แบบเก่าถือว่าต้องใช้ได้โดยไม่มีสัญญาณ ตอนนี้ลุงใช้อินเทอร์เน็ตได้ และ (2) แบบเก่ามีหลายบทบาท ตอนนี้รุ่นแรกมีคนเดียวทำทุกอย่าง ส่วนที่ยืมจากแบบเก่ามาใช้ต่อ: กดน้อย ปุ่มใหญ่ "พ่นสูตรเดิม" รูปขวดของสวน ขวดใหม่ที่ยังไม่รู้สาร "รอระบุสาร" การไม่ลบข้อมูลจริง และการเก็บค่ากลุ่มยาลงในบันทึกตอนพ่น
- ข้อมูลวิชาการทุกตัวเลขในเอกสารนี้อ่านจากไฟล์ใน data/ ไม่ได้แต่งขึ้นเอง ข้อที่ยังไม่มีข้อมูลเขียนว่า "รอค่า" และอยู่ในหัวข้อ 7

## 0. ภาพรวม

แอปช่วยลุงสามเรื่องตอนพ่นยา: จดว่าพ่นอะไรไปแล้ว (แปลงชื่อบนขวดเป็นกลุ่มยาให้เอง) บอกว่าครั้งหน้าควรใช้กลุ่มไหนเพื่อไม่ให้แมลงและเชื้อดื้อยา พร้อมแผนสลับกลุ่มสารล่วงหน้า 3 รุ่นต่อศัตรูพืช (คำตัดสิน 11 ธ.ค. ข้อ 5) และบอกตอนหัวค่ำว่าพรุ่งนี้เช้าฝนจะชะยาไหม พร้อมคิดค่ายาให้เห็นเป็นเงินต่อถังและต่อเดือน

ผู้ใช้มีคนเดียวคือลุง เข้าแอปด้วยบัญชี Google เจ้าของโปรเจกต์ดูข้อมูลด้วยการเข้าบัญชีเดียวกัน ข้อมูลออกแบบให้มีหลายสวนหลายผู้ใช้ได้ในอนาคตโดยไม่ต้องรื้อ

---

## 1. โครงสร้างข้อมูล

### 1.1 หลักที่ใช้

1. **แยกข้อมูลอ้างอิงออกจากข้อมูลของผู้ใช้**
   - ข้อมูลอ้างอิง (ยา สาร กลุ่มยา ศัตรูพืช รุ่นแมลง กติกาโรค คู่ผสม รูป) อ่านอย่างเดียว ฝังมาในแอปเป็นไฟล์ `reference.json` ที่สร้างจาก data/*.csv ด้วยสคริปต์ (ไม่แก้ไฟล์ใน data/) อัปเดตด้วยการส่ง APK ใหม่ ทุกตารางมีที่มาและรุ่นข้อมูล
   - ข้อมูลของผู้ใช้ (บันทึกการพ่น สิ่งที่เจอ ขวดของสวน ราคา รูป) อยู่ใน Cloud Firestore ใต้เอกสารของสวน
2. **เก็บในเครื่องและซิงก์**: ใช้ระบบเก็บข้อมูลในเครื่องของ Firestore เอง (offline persistence เปิดเป็นค่าเริ่มต้นบน Android ตั้งขนาดแคชไม่จำกัด) ทุกการบันทึกลงเครื่องก่อนทันที แล้ว Firestore ส่งขึ้นเองเมื่อมีสัญญาณ ไม่ต้องเขียนระบบซิงก์เอง เหตุผล: ลุงใช้อินเทอร์เน็ตได้ ข้อนี้มีไว้กันกรณีสัญญาณในสวนหลุดชั่วคราวเท่านั้น และการเขียนระบบซิงก์เองจะกินเวลา 1 ถึง 2 สัปดาห์จาก 4 สัปดาห์ที่มี เจ้าของตัดสินแล้ว 9 ธ.ค. 2569 ให้ใช้แบบนี้ ไม่ทำฐานข้อมูลในเครื่องแยก (หัวข้อ 7.1)
3. **บันทึกเก็บค่าตอนพ่นไว้ด้วยเสมอ** (snapshot): แต่ละขวดในบันทึกการพ่นเก็บรหัสสาร กลุ่มยา ราคาต่อหน่วย และรุ่นของข้อมูลอ้างอิงตอนบันทึก ถ้าวันหลังข้อมูลอ้างอิงเปลี่ยน ประวัติเดิมยังถูกตามที่เห็นตอนนั้น และแอปคำนวณใหม่ได้ถ้าต้องการ
4. **ไม่ลบจริง**: ลบรายการ = ตั้ง `deleted = true` พร้อมเวลา แอปซ่อนไว้แต่ยังกู้ได้
5. **รองรับหลายสวน**: ข้อมูลทุกชิ้นอยู่ใต้ `farms/{farmId}` ผู้ใช้เข้าถึงสวนผ่านรายชื่อสมาชิกของสวน รุ่นแรกมีสวนเดียว สมาชิกคนเดียว
6. วันที่เก็บเป็น ISO (ค.ศ.) แสดงบนจอเป็น พ.ศ. เช่น 26 ธ.ค. 2569 เวลาเป็นเวลาไทย

### 1.2 ข้อมูลอ้างอิงในเครื่อง: `reference.json` (ไฟล์ JSON อ่านอย่างเดียว โหลดเข้าหน่วยความจำตอนเปิดแอป)

สร้างด้วยสคริปต์ `tool/build_reference.py` อ่าน data/*.csv แล้วเขียน `assets/reference.json` พร้อมตรวจความครบ (เช่น ทุกชนิดที่มีแถว generation ต้องมีแถว `is_app_value = 1` หนึ่งแถว) ถ้าตรวจไม่ผ่านให้หยุดสร้าง

ข้อตรวจเพิ่มตามคำตัดสินเจ้าของ 9 ธ.ค. 2569 (หยุดสร้างถ้าไม่ผ่าน)
- แมลงและไรทุกชนิดใน pests.csv ต้องมีแถว `is_app_value = 1` (ชนิดที่ไม่มีค่ารุ่นจริงต้องมีแถวค่าประมาณ `is_estimate = 1` ในไฟล์ แอปไม่สร้างค่าเอง)
- `days_from_gen_start` ต้องว่าง หรือเป็นตัวเลขตั้งแต่ 0 และน้อยกว่า `rotation_window_days` ของชนิดนั้น
- `once_per_generation` ต้องเป็น 1 หรือว่าง `rainfast_hours` ต้องเป็นตัวเลขหรือว่าง `bee_toxicity` ต้องเป็น `high` `moderate` `low` หรือว่าง (ขยายตามคำตัดสิน Q43 11 ธ.ค. 2569) `bee_verified` ต้องเป็น 0 หรือ 1 ค่าอื่นให้หยุดสร้าง แถบเตือนผึ้งในแอปยังใช้เฉพาะ `high`

ข้อตรวจสำหรับ rotation_sequences.csv (ไฟล์มาแล้ว 11 ธ.ค. 2569 ปรับตามไฟล์จริง)
- `target_type` รับ 2 ค่าที่มีในไฟล์: `pest_group` (`target_id` = ชื่อ `visual_group` ใน pests.csv เช่น "เพลี้ยไฟ") และ `disease` (`target_id` = id โรคใน pests.csv) ค่าอื่นหยุดสร้าง
- `role` รับ `rotation` (ต้องมี `step` เป็น 1, 2, 3 ... ต่อกันในเป้าเดียวกัน) และ `supplementary` (`step` ว่าง) ค่าอื่นหยุดสร้าง
- `active_ingredient_ids`: `;` คั่นสารที่ให้เลือกได้ (ใช้ตัวใดตัวหนึ่ง) `+` คั่นสารในสูตรผสม (ต้องมีครบทุกตัว) สคริปต์แยกเป็นรายการของรายการ เช่น `a;b+c` = [[a], [b, c]] ทุก id ต้องมีใน active_ingredients.csv
- `moa_group_code` ต้องมีใน moa_groups.csv / ทุก id ใน `basis_pest_ids` ต้องมีใน pests.csv / `inferred_for_group` ต้องเป็น 0 หรือ 1

ข้อตรวจสำหรับ spray_intervals.csv (ใหม่ แก้ 11 ธ.ค. 2569 ตามไฟล์ 20 แถว 18 คอลัมน์)
- `target_type` + `target_id` ใช้ค่าชุดเดียวกับ rotation_sequences.csv
- **คีย์แถว = (`target_type`, `target_id`, `applies_to_active_ingredient_ids`)** เป้าหมายเดียวมีได้หลายแถว (เช่น ราแป้ง: กำมะถัน 7 วัน เบโนมิล 10 วัน) สารหนึ่งตัวต้องไม่อยู่ใน applies_to ของสองแถวในเป้าหมายเดียวกัน และแถวที่ applies_to ว่างมีได้ไม่เกิน 1 แถว
- `hint_interval_text_th` + `hint_source_ids` (คำตัดสิน Q42): มีได้เฉพาะแถว `user_setting` แสดงใต้ช่องตั้งค่าเองเท่านั้น ห้ามใช้เป็นระยะห่าง
- `v2_interval_days_by_moa_group`: รุ่น 1 ไม่อ่าน สคริปต์ไม่ส่งเข้า reference.json
- `interval_basis` ต้องเป็น `source` หรือ `user_setting` / ถ้าเป็น `source` ต้องมี `interval_days_min` เป็นจำนวนเต็มบวก / ถ้าเป็น `user_setting` ช่องระยะห่างต้องว่าง
- `sprays_per_outbreak_typical` เป็นข้อความ (เช่น "2-3") แอปแสดงอย่างเดียว ไม่ใช้คำนวณ
- `applies_to_active_ingredient_ids` (ว่าง = ใช้กับทุกสาร ตอนนี้มีค่าเฉพาะแถวราแป้ง = `sulfur`) ทุก id ต้องมีใน active_ingredients.csv
- active_ingredients.csv: `max_per_year` ต้องเป็นจำนวนเต็มบวกหรือว่าง

| ตาราง | มาจาก | คอลัมน์หลัก | ใช้ทำอะไร |
|---|---|---|---|
| `ref_meta` | สคริปต์ | `ref_version` (วันที่สร้าง + ค่า hash ของไฟล์ CSV), `built_at` | บันทึกลงในทุกการพ่น |
| `active_ingredient` | active_ingredients.csv | `id`, `name_th`, `name_en`, `type`, `moa_system`, `moa_group_code`, `moa_subgroup`, `thai_status`, `precautions`, `once_per_generation` (1 = ใช้ได้ 1 ครั้งต่อรุ่น ว่าง = ใช้กติกา 3 ครั้ง ตอนนี้มีค่า 1 คือ hexythiazox และ propargite ตามคำตัดสิน Q37), `rainfast_hours` (ชั่วโมงปลอดฝนหลังพ่น ตอนนี้สารฆ่าแมลงและไรเป็น 24 ทุกตัว เป็นค่าทั่วไปจาก insect2562 สารป้องกันโรคยังว่าง ช่องว่างใช้ค่าตั้งต้นจาก docs/weather-rules.md), `bee_toxicity` (`high` / `moderate` / `low` / ว่าง ตามคำตัดสิน Q43 อ่านตรงจากไฟล์ ไม่คำนวณจาก precautions แถบเตือนผึ้งใช้เฉพาะ `high` จำนวนสารอ่านจากไฟล์ ไม่ฝังในเอกสารหรือโค้ด), `bee_verified` (1 = ยืนยันแล้ว 0 = ยังไม่ยืนยัน), `verification_status`, `source_ids`, `max_per_year` (ใหม่ คำตัดสิน Q27 ตอนนี้มีค่าเฉพาะเฮกซีไทอะซอกซ์ = 2 `verification_status` = "แหล่งข้อมูลขัดแย้งกัน" ว่าง = ไม่มีเพดาน **ความหมายในแอป = นับย้อนหลัง 365 วันจากวันนี้ ไม่ใช่ปีปฏิทิน** เหมือนกติกาต่อปีของโรค) | แปลงขวดเป็นสารและกลุ่ม กติกา 1 ครั้งต่อรุ่น เพดานต่อ 365 วัน ชั่วโมงปลอดฝน เตือนผึ้ง เตือนสารห้ามใช้ หน้าตาราง S19 |
| `moa_group` | moa_groups.csv (เฉพาะแถวกลุ่มหลัก) | `moa_system`, `group_code`, `group_name_and_moa`, `resistance_risk` | หน้า "ข้อมูลเพิ่มเติม" (S9) |
| `product` | registered_products.csv และ uncle_products.csv เมื่อ ya ทำเสร็จ | `id` (= เลขทะเบียน), `trade_name`, `ai_ids` (แยก `+` เป็นรายการ), `concentration_formulation`, `formulation_code` (WP WG SC SL EC ...), `registration_number`, `registration_expiry`, `registrant`, `label_phi_days_durian`, `list_source` (`registered` / `uncle`), `verification_status` | รายการให้ลุงเลือกจากชื่อบนขวด |
| `pest` | pests.csv | `id`, `type` (โรค/แมลง/ไร), `name_th`, `name_th_alt`, `visual_group`, `notes` | ตัวเลือกตอนบันทึกสิ่งที่เจอ |
| `pest_window` | pest_life_cycle.csv เฉพาะแถว `is_app_value = 1` | `pest_id`, `window_days` (= `rotation_window_days`), `is_estimate` | ความยาว 1 รุ่นของแต่ละชนิด ห้ามคำนวณจากคอลัมน์อื่น |
| `pest_stage_offset` | pest_life_cycle.csv แถวระยะ (egg, nymph_or_larva, pupa, adult) | `pest_id`, `stage`, `days_from_gen_start` (null ได้), `stage_desc_th` (คำอธิบายระยะใต้แถบเลื่อน S10 ตอนนี้มี 24 จาก 34 แถว ช่องว่างแสดงชื่อระยะอย่างเดียว) | เลื่อนวันจบรุ่นตามระยะที่ลุงเห็น (หัวข้อ 2.2) และกำหนดจำนวนช่องของแถบเลื่อนระยะใน S10 (ชนิดหนึ่งมีกี่แถวระยะ แถบก็มีกี่ช่อง เรียง ไข่ → ตัวอ่อน/หนอน → ดักแด้ → ตัวเต็มวัย) ค่าที่มีคือผลรวม `days_min` ของระยะก่อนหน้าที่ durian-expert คิดไว้ในไฟล์ แอปไม่คำนวณเอง **ช่องว่าง (12 จาก 34 แถวระยะ) เก็บเป็น null แปลว่า "นับเต็มรุ่นจากวันที่เห็น" ห้ามแปลงเป็น 0 และห้ามตีความว่ารุ่นจบแล้ว** |
| `visual_group` | สร้างจาก `pest` + `pest_window` | `name`, `type`, `window_days` (ค่าต่ำสุดของชนิดในกลุ่มที่มีค่า), `window_pest_id` (ชนิดที่ให้ค่านั้น), `is_estimate` | ใช้เมื่อลุงไม่รู้ชนิด |
| `recommendation` | recommendations.csv | `pest_id`, `ai_ids`, `formulation`, `rate`, `timing_or_threshold`, `phi_days`, `recommendation_type`, `verification_status`, `source_ids` | บอกว่ากลุ่มไหนมีคำแนะนำทางการสำหรับศัตรูตัวนั้น |
| `disease_rule` | disease_rules.csv | `disease_id`, `frac_group`, `ai_ids`, `risk_months` (ตัวเลข 12 บิต แปลงจากข้อความ), `risk_months_text`, `max_consecutive` (ว่าง = ไม่มีเพดาน), `max_per_year_low` (ถ้าเป็นช่วงเช่น 6-8 ใช้ค่าต่ำ), `max_per_year_text`, `app_message_th`, `crop_basis` | กติกาฝั่งโรค |
| `tank_mix_warning` | tank_mix_warnings.csv | `item_a`, `item_b` (แต่ละฝั่งเป็นรายการ id สาร หรือรหัสประเภท ดูข้างล่าง), `problem_type`, `farmer_message`, `source_ids`, `verification_status` | เตือนการผสม |
| `pest_identification` | pest_identification.csv | ทุกคอลัมน์ | คลังวิธีจำแนก |
| `pest_image` | pest_images.csv + ไฟล์ใน data/pest_images | `pest_id`, `asset_path`, `shows`, `photographer_or_owner`, `license_status` | คลังรูป |
| `source` | sources.csv | ทุกคอลัมน์ | แสดงที่มาในหน้า "ข้อมูลเพิ่มเติม" |
| `rotation_sequence` | rotation_sequences.csv | `target_type` (`pest_group` / `disease`), `target_id`, `step`, `role` (`rotation` / `supplementary`), `moa_group_code`, `ai_options` (แยกจาก `active_ingredient_ids`: `;` = เลือกได้, `+` = สูตรผสม), `basis_pest_ids`, `inferred_for_group`, `reason_th`, `source_ids`, `verification_status` | ลำดับกลุ่มสารของแผนสลับกลุ่มสาร (หัวข้อ 2.8) `role = supplementary` แสดงเป็นแถวเสริม "ใช้เสริมได้ต่อเนื่อง" ไม่อยู่ในลำดับสลับ `reason_th` และที่มาแสดงใน S9 |
| `spray_interval` | spray_intervals.csv (ใหม่ คีย์แถว = target_type + target_id + applies_to) | `target_type`, `target_id`, `basis_pest_ids`, `inferred_for_group`, `interval_days_min`, `interval_days_max`, `interval_days_lifecycle`, `interval_basis` (`source` / `user_setting`), `sprays_per_outbreak_typical`, `timing_note_th`, `applies_to_active_ingredient_ids` (ว่าง = ทุกสาร), `source_ids`, `verification_status` | ระยะห่างการพ่นและจำนวนครั้งต่อรุ่น (หัวข้อ 2.9) วันพ่นในแผน S11 S18 S20 |
| `pest_non_chem` | pests.csv คอลัมน์ `non_chemical_control` | `pest_id`, `visual_group`, `text` | แสดงวิธีจัดการโดยไม่ใช้สาร สำหรับ 8 กลุ่มที่ไม่มีลำดับสาร (หัวข้อ 2.8) |
| `weather_rule` | ค่าจาก docs/weather-rules.md หัวข้อ 8 ของ fon (ใส่ในสคริปต์ ไม่อยู่ใน data/ และ dev ไม่ใส่ตัวเลขเอง) บวก key ที่แอปเพิ่ม: `delta_t_mode` (= `high_only` ตามคำตัดสิน 11 ธ.ค. ข้อ 2) `evening_retry_time` `backup_notify_time` | `key`, `value_min`, `value_max`, `status` (`ค่าชั่วคราว` / `รอค่า`), `source` (หัวข้อใน weather-rules.md) | เกณฑ์พ่นพรุ่งนี้ แก้ค่าได้โดยไม่แก้โค้ด |

**รหัสประเภทในตารางคู่ผสม**: บางแถวของ tank_mix_warnings.csv ไม่ใช่ชื่อสาร แต่เป็นข้อความประเภท สคริปต์แปลงข้อความที่มีอยู่จริงในไฟล์เป็นรหัส ถ้าเจอข้อความที่ไม่รู้จักให้หยุดสร้าง

| ข้อความในไฟล์ | รหัส | แอปใช้อย่างไร |
|---|---|---|
| สารกำจัดแมลง สารกำจัดไร หรือยากันราทุกชนิด | `ANY_PESTICIDE` | ตรงกับขวดที่สารเป็นสารกำจัดแมลง ไร หรือโรค |
| ฮอร์โมนพืชหรือสารควบคุมการเจริญเติบโต | `HORMONE` | ตรงกับขวดที่ลุงตั้งประเภทเป็นฮอร์โมน |
| สารปฏิชีวนะ (ยาฆ่าเชื้อแบคทีเรีย) | `ANTIBIOTIC` | ตรงกับขวดประเภทยาปฏิชีวนะ |
| ยากันราที่อยู่กลุ่มเดียวกัน / ยากันราอีกตัวในกลุ่มเดียวกัน | `SAME_FUNGICIDE_GROUP` | ตรงเมื่อมียากันรา 2 ขวดขึ้นไปกลุ่มเดียวกันในถังเดียว |
| สารใดก็ได้ / สารอื่นที่ฉลากไม่ได้บอกว่าผสมกันได้ | `GENERAL_ADVICE` | แสดงเป็นคำแนะนำทั่วไปเมื่อมี 2 ขวดขึ้นไป |
| น้ำที่เป็นกรดจัดหรือด่างจัด / น้ำหรือปุ๋ยที่ละลายแล้วเป็นด่างจัด / น้ำที่เป็นกรด หรือสารเสริมที่ทำให้เป็นกรด / อากาศร้อนจัดหรืออากาศแห้งมาก | `CONDITION_*` | ไม่ใช่คู่ขวด แสดงเป็นข้อควรระวังเมื่อมีสารฝั่ง A ในถัง |

### 1.3 ข้อมูลของผู้ใช้ใน Firestore

```
users/{uid}
  display_name, email, created_at, last_farm_id

farms/{farmId}
  name                  "สวนของฉัน"       ค่าเริ่มต้นบนจอ ลุงแก้ได้
  member_uids           [uid]            รุ่นแรกมีคนเดียว
  roles                 {uid: "owner"}   เผื่ออนาคต รุ่นแรกไม่ใช้
  location              {lat, lng}       จากหมุดที่ลุงเลื่อนเอง
  location_confirmed_at timestamp        null = ยังไม่ยืนยัน แอปไม่ดึงพยากรณ์
  location_method       "map_pin" | "gps_at_farm_confirmed"
  default_tank_liters   ขนาดถังที่ลุงใช้ (ถามตอนพ่นครั้งแรก)
  default_spray_start   "06:00"  default_spray_end "10:00"  (ถามตอนเปิดแท็บ "สภาพอากาศพรุ่งนี้" ครั้งแรก)
  created_at, updated_at

farms/{farmId}/farm_products/{id}           ขวดของสวน
  ref_product_id        id ใน reference.json หรือ null ถ้าเป็นขวดที่ไม่อยู่ในรายการ
  display_name          ชื่อที่ลุงเห็นบนขวด
  kind                  "pesticide" | "foliar_fertilizer" | "spreader" | "hormone" | "antibiotic" | "biological" | "other"
  counts_for_rotation   true เฉพาะ pesticide ที่รู้กลุ่ม
  ai_ids                สำเนาจาก reference (แก้ได้เมื่อเป็นขวดนอกรายการ)
  status                "ok" | "need_ingredient" (ขวดนอกรายการ ยังไม่รู้สาร)
  pack_size, pack_unit  เช่น 1000, "ml" | 1, "kg"
  price_baht            ราคาขวดล่าสุด (ว่างได้)
  price_updated_at
  last_dose_per_tank, last_dose_unit   ค่าที่ใช้ครั้งก่อน เติมให้อัตโนมัติ
  photo_id              รูปขวดที่ลุงถ่าย (ไม่บังคับ)
  deleted, created_at, updated_at

farms/{farmId}/sprays/{id}                  การพ่น 1 ครั้ง
  sprayed_on            "2026-12-12"
  started_at            timestamp (ไม่บังคับ)
  scope                 "whole_farm"  (รุ่นแรกค่าเดียว)
  tank_liters           ขนาดถัง
  tank_count            จำนวนถัง
  target_pest_ids       ["chili_thrips"] หรือว่าง
  target_visual_group   "เพลี้ยไฟ" ถ้าเลือกระดับกลุ่ม
  observation_ids       สิ่งที่เจอที่เกี่ยวข้อง
  items: [                                  1 แถวต่อ 1 ขวด
    { farm_product_id, ref_product_id, display_name, kind,
      ai_ids, groups: [{system:"IRAC", code:"4", subgroup:"4A"}],
      counts_for_rotation, dose_per_tank, dose_unit,
      price_per_unit_snapshot, cost_per_tank_snapshot }
  ]
  cost_per_tank         รวมทุกขวดที่มีราคา
  cost_total            cost_per_tank × tank_count
  items_without_price   จำนวนขวดที่ยังไม่มีราคา
  warnings_shown        [{type:"same_group_limit"|"group_resting"|"bee"|"banned"|"unregistered"|"tank_mix"|"no_mix_data", text}]
  ref_version
  note, deleted, created_at, updated_at

farms/{farmId}/observations/{id}            สิ่งที่เจอ
  seen_on               "2026-12-03"
  pest_type             "แมลง" | "ไร" | "โรค"
  pest_id               ชนิด หรือ null
  visual_group          กลุ่มที่ตาเห็น หรือ null (ถ้า null และ pest_id null = รู้แค่ประเภท เช่น "ไร")
  stage                 "egg" | "nymph_or_larva" | "pupa" | "adult" | "unsure" ("unsure" = ติ๊ก "ไม่ทราบระยะ")
  window_days           ค่าที่ใช้ตอนบันทึก
  window_is_estimate    bool
  window_source_pest_id ชนิดที่ให้ค่า window_days
  stage_offset_days     days_from_gen_start ของระยะที่เห็น หรือ null ("ไม่แน่ใจ" หรือช่องว่างในไฟล์ = นับเต็มรุ่น)
  gen_start_on          seen_on - stage_offset_days  (null → seen_on)       วันเริ่มรุ่นนี้
  next_gen_on           seen_on + (window_days - stage_offset_days)  (null → seen_on + window_days)
                        "วันจบรุ่น" ตามสูตรเจ้าของ = วันแรกของรุ่นถัดไป
  window_end_on         next_gen_on - 1 วัน                 วันสุดท้ายของรุ่นนี้ (ที่จอแสดง "รุ่นนี้นับถึง")
  photo_ids             []
  note
  status                "open" | "closed"
  follow_up             {checked_on, result: "หาย"|"ลดลง"|"เท่าเดิม"|"มากขึ้น", note}
  deleted, created_at, updated_at

farms/{farmId}/photos/{id}                   รูป (เอกสารละ 1 รูป แยกออกจากรายการเพื่อให้รายการโหลดเร็ว)
  jpeg_base64           ย่อเหลือด้านยาวไม่เกิน 1024 พิกเซล คุณภาพ 70 (ราว 100-200 KB)
  width, height, taken_at, linked_type ("observation"|"product"|"feedback"), linked_id
  (ต้นฉบับเต็มเก็บในเครื่องเท่านั้น)

farms/{farmId}/spray_plans/{id}              แผนพ่นพรุ่งนี้ (แท็บ "สภาพอากาศพรุ่งนี้" ใน S11)
  plan_date             วันที่จะพ่น
  window_start, window_end   "06:00","10:00"
  status                "waiting" | "decided" | "cancelled" | "sprayed"
  verdict               "go" | "unsure" | "postpone"
  reasons               [{rule, text, value}]
  forecast_run_at       เวลารอบพยากรณ์ที่ใช้
  fetched_at
  hourly                สรุปรายชั่วโมงเฉพาะช่วงพ่นและ 12 ชม.หลังพ่น (ไว้เทียบกับของจริงภายหลัง)
  actual_result         ลุงตอบตอนเช้า: "พ่นแล้ว" | "เลื่อน" | "ฝนตกหลังพ่น"
  created_at, updated_at

farms/{farmId}/feedback/{id}                 "แจ้งปัญหา"
  text, photo_ids, screen (หน้าที่กดปุ่ม), app_version, created_at, shared_to_line (bool)
```

**ส่วนที่เพิ่ม 11 ธ.ค. 2569 (Q12–Q30)** ทุกเอกสารมี `deleted, created_at, updated_at` เหมือนข้างบน

```
farms/{farmId}  (ฟิลด์เพิ่ม)
  flowering_periods     [{from:"2027-01-20", to:"2027-02-15"}]   ช่วงดอกบานที่ผู้ใช้ตั้งใน S17 ใช้กับแถบแดงผึ้ง (หัวข้อ 2.5)
  caution_ack_at        timestamp   กด "รับทราบ" ในหน้าข้อควรระวังครั้งแรก (S0x) แล้ว ไม่แสดงซ้ำ

farms/{farmId}/sprays/{id}  (ฟิลด์เพิ่ม)
  method                "spray" (ค่าเริ่มต้น) | "wound_paint"   ทาแผลรากเน่าโคนเน่า (หัวข้อ 2.10)
                        นับในกติกาโรค (หัวข้อ 2.4) เหมือนการพ่น แต่ไม่ใช้วางวันในแผนพ่น

farms/{farmId}/pest_settings/{targetKey}     "ปกติพ่นทุกกี่วัน" ที่ผู้ใช้ตั้งเอง (คำตัดสิน Q21)
  targetKey             "pest_group:เพลี้ยไฟ" | "disease:anthracnose"   ตรงกับ target_type:target_id ของ spray_intervals
  interval_days         จำนวนเต็มบวก
  set_at
  (ไม่มีเอกสาร = ใช้ค่าจาก spray_intervals ตามหัวข้อ 2.9 ลบเอกสาร = กลับไปใช้ค่าตามเอกสาร)

farms/{farmId}/calendar_entries/{id}         งานในปฏิทินที่บันทึกเอง (S20) ไม่รวมการพ่นสาร
  kind                  "water" | "fertilizer" | "wound_check"
  date                  "2026-12-12"
  status                "done" | "planned"
  note                  ข้อความสั้น (ไม่บังคับ) เช่น ชื่อปุ๋ย
  reminder_rule_id      ถ้าเกิดจากรอบเตือน (null ถ้าบันทึกเอง)
  observation_id        เฉพาะ wound_check: การสำรวจรากเน่าโคนเน่าที่เป็นต้นเรื่อง

farms/{farmId}/reminder_rules/{id}           รอบเตือนที่ผู้ใช้ตั้งเอง หรือรอบตรวจแผลที่แอปสร้าง
  kind                  "water" | "fertilizer" | "wound_check"
  every_days            จำนวนเต็มบวก (water/fertilizer ผู้ใช้ตั้ง / wound_check = interval_days_min ของรากเน่าโคนเน่าจาก spray_intervals)
  start_on              วันแรก
  notify_time           "07:00"
  active                bool  (wound_check ปิดเมื่อผู้ใช้กด "แผลแห้งแล้ว")
  observation_id        เฉพาะ wound_check
```
แอปไม่คำนวณว่าควรให้น้ำหรือใส่ปุ๋ยเมื่อไร (คำตัดสิน Q19 การคำนวณไว้รุ่น 2) รอบเตือนเป็นค่าที่ผู้ใช้ตั้งเองล้วน รายการ "planned" ในปฏิทินคำนวณจาก `reminder_rules` ตอนแสดงผล ไม่สร้างเอกสารล่วงหน้า เอกสาร `calendar_entries` เกิดเมื่อผู้ใช้กดว่าทำแล้วหรือบันทึกเอง

**แผนสลับกลุ่มสาร (S11 แท็บแรก) และวันพ่นในแผนไม่เก็บลง Firestore** คำนวณใหม่ทุกครั้งที่เปิดจาก `sprays` `observations` `pest_settings` `rotation_sequence` และ `spray_interval` (หัวข้อ 2.8 2.9) จึงไม่มีข้อมูลค้างที่ต้องย้ายเมื่อกติกาเปลี่ยน S18 และ S20 ใช้ผลชุดเดียวกัน

กฎความปลอดภัย (หัวข้อ 1.4) ครอบคลุมคอลเลกชันใหม่อยู่แล้วเพราะอยู่ใต้ `farms/{farmId}` ไม่ต้องแก้ ไม่มีการลบหรือย้ายข้อมูลเดิม (ฟิลด์ใหม่ว่างได้ เอกสารเก่าที่ไม่มี `method` ถือเป็น "spray")

**ในเครื่องอย่างเดียว (ไม่ซิงก์)**: ค่าตั้งค่าเล็ก ๆ ใน SharedPreferences (เช่น เปิดแจ้งเตือนแล้วหรือยัง) และรูปต้นฉบับในโฟลเดอร์ของแอป

### 1.4 ความปลอดภัยของข้อมูล (Firestore Security Rules)

```
match /farms/{farmId} {
  allow read, update: if request.auth.uid in resource.data.member_uids;
  allow create: if request.auth.uid in request.resource.data.member_uids;
  match /{sub=**} {
    allow read, write: if request.auth.uid in
      get(/databases/$(database)/documents/farms/$(farmId)).data.member_uids;
  }
}
match /users/{uid} { allow read, write: if request.auth.uid == uid; }
```
ไม่มีใครอ่านข้อมูลสวนอื่นได้ เมื่อจะขายในอนาคต เพิ่มสมาชิกและบทบาทใน `member_uids` / `roles` ได้โดยไม่ย้ายข้อมูล

### 1.5 ขนาดเทียบกับโควตาฟรีของ Firestore (ประเมิน)

ลุงพ่นราว 2 ถึง 8 ครั้งต่อเดือน บันทึกสิ่งที่เจอไม่กี่ครั้ง รูปราว 10 ถึง 30 รูปต่อเดือน รวมต่อปีไม่ถึง 100 MB และอ่าน/เขียนวันละไม่ถึงพันครั้ง ต่ำกว่าโควตาฟรีมาก (ตัวเลขโควตาตรวจในหัวข้อ 4)

---

## 2. ตรรกะการคำนวณ (ฟีเจอร์ 2 และ 3)

### 2.1 ความยาว 1 รุ่น (ใช้ทั้งฟีเจอร์ 2 และ 3)

```
function windowFor(pestType, visualGroup, pestId):
    # ลุงรู้ชนิด
    if pestId != null:
        row = pest_window[pestId]                # แถว is_app_value = 1 เท่านั้น
        if row: return (row.window_days, row.is_estimate, pestId)
        visualGroup = pest[pestId].visual_group  # ชนิดนี้ไม่มีค่า ใช้กลุ่มของมัน
    # ลุงรู้แค่กลุ่มที่ตาเห็น
    if visualGroup != null:
        g = visual_group[visualGroup]            # ค่าต่ำสุดของชนิดในกลุ่มที่มีค่า
        if g.window_days != null: return (g.window_days, g.is_estimate, g.window_pest_id)
    # ลุงรู้แค่ประเภท (เช่น "ไร")
    if pestType in ("แมลง","ไร"):
        candidates = [pest_window[p] for p in pest where p.type == pestType and p in pest_window]
        best = min(candidates, by window_days)   # ค่าสั้นสุดของประเภทนั้น
        return (best.window_days, best.is_estimate, best.pest_id)
    return NOT_INSECT                            # โรค ไม่มีรุ่น ใช้กติกาหัวข้อ 2.4

function stageOffset(srcPestId, stage):
    # คำตัดสินข้อ 8: ระยะที่เห็นเลื่อนวันจบรุ่น
    if stage == "unsure": return null            # นับเต็มรุ่นจากวันที่เห็น
    return pest_stage_offset[srcPestId][stage]   # ใช้ชนิดเดียวกับที่ให้ค่า W
                                                 # null (ช่องว่างในไฟล์) = นับเต็มรุ่น ไม่ใช่ 0 ไม่ใช่ "จบแล้ว"
                                                 # มีค่า: สคริปต์รับประกันแล้วว่า 0 <= d < W
```
- ทุกครั้งที่ `is_estimate = 1` จอต้องมีคำว่า "ค่าประมาณ" ติดกับตัวเลข
- คำตัดสินข้อ 9: แมลงและไรทุกชนิดมีค่ารุ่นเสมอ ชนิดที่ไม่มีแหล่งกำหนดตรง (เช่น หนอนกินใบ หนอนบุ้ง หนอนม้วนใบ) ใช้แถวค่าประมาณ `is_estimate = 1` ในไฟล์ข้อมูล ค่ารุ่นที่เปลี่ยนตามคำตัดสิน 11 ธ.ค. ข้อ 7 (durian-expert แก้ในไฟล์): ด้วงที่ไม่มีค่ารุ่น (เช่น ด้วงหนวดยาวเจาะลำต้น ด้วงกินใบ ด้วงงวง แมลงค่อมทอง) ใช้ 30 วัน และเพลี้ยหอยเกล็ดมะพร้าวใช้ 35 วัน ทั้งสองเป็นค่าประมาณ แอปอ่านจากไฟล์ ไม่ใส่ตัวเลขในโค้ด แอปขึ้นป้าย "ค่าประมาณ" และ**ไม่มีข้อความ "นับรอบไม่ได้" ที่ไหนในแอป** ถ้าแถวค่าประมาณยังไม่มา สคริปต์สร้าง reference.json หยุดสร้าง (หัวข้อ 1.2) แอปจึงไม่มีทางเจอชนิดที่ไม่มีค่า

### 2.2 ฟีเจอร์ 3: สิ่งที่เจอ รุ่นนี้นับถึงวันไหน

```
function saveObservation(seenOn, pestType, visualGroup, pestId, stage, photos):
    (W, est, srcPest) = windowFor(pestType, visualGroup, pestId)
    d = stageOffset(srcPest, stage)
    obs.window_days = W; obs.window_is_estimate = est; obs.window_source_pest_id = srcPest
    obs.stage_offset_days = d                          # เก็บ null ตามจริง ไม่แปลงเป็น 0
    if d == null:                                      # นับเต็มรุ่นจากวันที่เห็น
        obs.gen_start_on = seenOn
        obs.next_gen_on  = seenOn + W days
    else:
        obs.gen_start_on = seenOn - d days
        obs.next_gen_on  = seenOn + (W - d) days       # "วันจบรุ่น" ตามสูตรเจ้าของ
    obs.window_end_on = obs.next_gen_on - 1 day        # วันสุดท้ายของรุ่นที่จอแสดง
    obs.status = "open"
    scheduleReminder(obs.window_end_on, "ถึงวันติดตามผล: <ชื่อศัตรูพืช> ที่พบเมื่อ <วันที่> ยังพบอยู่หรือไม่")

function previewObservation(...):                     # S10 เรียกทุกครั้งที่เลื่อนแถบระยะหรือติ๊ก "ไม่ทราบระยะ"
    # สูตรเดียวกับ saveObservation แต่ไม่บันทึก คืน gen_start_on และ window_end_on ให้จอแสดงทันที
```
- **ระยะที่พบ** (เลือกด้วยแถบเลื่อนใน S10 ตามคำตัดสิน 11 ธ.ค. ข้อ 6 ช่องของแถบมาจากแถวระยะของชนิดนั้น หรือติ๊ก "ไม่ทราบระยะ") ใช้เลื่อนวันจบรุ่นตามคำตัดสินข้อ 8: วันจบรุ่น = วันที่เห็น + (ความยาวรุ่น − `days_from_gen_start` ของระยะนั้น) ค่า `days_from_gen_start` อ่านจาก pest_life_cycle.csv ของชนิดที่ให้ค่า W (ค่าที่มีคือผลรวม `days_min` ของระยะก่อนหน้า durian-expert คิดไว้ในไฟล์) แอปไม่คำนวณจาก `days_min` / `days_typical` เอง
- "ไม่ทราบระยะ" หรือระยะที่ช่องในไฟล์ว่าง: **นับเต็มรุ่นจากวันที่พบ** เก็บ `stage_offset_days = null` ห้ามบันทึกเป็น 0 และห้ามถือว่ารุ่นจบแล้ว จอขึ้นบรรทัด "ไม่มีข้อมูลระยะนี้ จึงนับเต็มรุ่นจากวันที่พบ เพื่อความปลอดภัย"
- ชนิดที่ไม่มีแถวระยะในไฟล์เลย (เช่น หนอนกินใบหลายชนิดที่ใช้ค่าประมาณ) หรือมีแถวเดียว (เช่น เพลี้ยหอยเกล็ดทุเรียนมีแค่ตัวเต็มวัย): ไม่แสดงแถบเลื่อน (แถบ 1 ช่องไม่มีประโยชน์) แสดงข้อความเดียวกับ "ไม่ทราบระยะ" และนับเต็มรุ่น หรือถ้าแถวเดียวนั้นมีค่า ใช้ค่านั้น (dev เลือก เพราะแถบที่เลื่อนไม่ได้ทำให้งง)
- **คำตัดสิน 11 ธ.ค. ข้อ 3 (วิธีนับวันจบรุ่น)**: "วันจบรุ่น" ตามสูตร = วันแรกของรุ่นถัดไป (`next_gen_on`) จอแสดงวันก่อนหน้านั้น 1 วัน (`window_end_on`) และการสำรวจใหม่ไม่ลดช่วงงดใช้ที่เริ่มไปแล้ว (หัวข้อ 2.3 ข้อ "การเว้น")
- การตีความสูตร (เจ้าของยอมรับแล้ว 11 ธ.ค. ข้อ 3): แอปถือว่า "วันจบรุ่น" ในสูตรคือวันที่รุ่นนี้หมดและรุ่นถัดไปเริ่ม (`next_gen_on`) วันสุดท้ายที่นับเป็นรุ่นนี้จึงเป็นวันก่อนหน้านั้น 1 วัน แบบนี้เมื่อเห็นไข่ (`days_from_gen_start` = 0) หรือนับเต็มรุ่น รุ่นยาว W วันพอดี นับวันที่เห็นเป็นวันที่ 1 ตรงกับแบบเดิม
- ตัวอย่างจากไฟล์: เพลี้ยไฟพริก (chili_thrips) W = 14 `days_from_gen_start` ไข่ 0 / ตัวอ่อน 6 / ดักแด้ 12 / ตัวเต็มวัย ว่าง เห็นวันที่ 9 ธ.ค. 2569
  - ไข่: รุ่นถัดไปเริ่ม 9 ธ.ค. + 14 = 23 ธ.ค. → "สิ้นสุด 22 ธ.ค. 2569"
  - ตัวอ่อน: 9 ธ.ค. + (14 − 6) = 17 ธ.ค. → "รุ่นปัจจุบันเริ่มประมาณ 3 ธ.ค. สิ้นสุด 16 ธ.ค. 2569"
  - ดักแด้: 9 ธ.ค. + (14 − 12) = 11 ธ.ค. → "รุ่นปัจจุบันเริ่มประมาณ 27 พ.ย. สิ้นสุด 10 ธ.ค. 2569"
  - ตัวเต็มวัย (ช่องว่าง) หรือ ไม่ทราบระยะ: นับเต็มรุ่น → "สิ้นสุด 22 ธ.ค. 2569" พร้อม "ไม่มีข้อมูลระยะนี้ จึงนับเต็มรุ่นจากวันที่พบ เพื่อความปลอดภัย"
- บนจอใช้คำตาม mockup: "รุ่นปัจจุบันเริ่มประมาณ ... สิ้นสุด ..." "ระบบจะแจ้งเตือนให้ติดตามผลในวันที่ ..." และ "ในแต่ละรุ่นใช้สารกลุ่มเดียวกันได้ไม่เกิน 3 ครั้ง เมื่อครบแล้วต้องงดใช้กลุ่มนั้นตลอดรุ่นถัดไป"
- ปิดเรื่องอัตโนมัติไม่ได้ ลุงเป็นคนตอบในวันติดตามผล ถ้ายังพบ แอปเปิดรุ่นใหม่ต่อจากวันนั้น

### 2.3 ฟีเจอร์ 2 ฝั่งแมลงและไร: กลุ่มเดียวกันไม่เกิน 3 ครั้งต่อ 1 รุ่น แล้วเว้นทั้งรุ่นถัดไป (แบบเข้ม)

กติกาตามคำตัดสินเจ้าของข้อ 1 (9 ธ.ค. 2569): ใช้กลุ่มเดียวกันครบ 3 ครั้งในรุ่นหนึ่งแล้ว ต้องเว้นกลุ่มนั้นทั้งรุ่นถัดไป อ้างกรมวิชาการเกษตร (2566): "แล้วในช่วงเวลาถัดมาจะต้องหลีกเลี่ยงการใช้สารกลุ่มเดิมซ้ำกันกับสารที่ใช้ในช่วงอายุขัยแรก" ข้อความนี้แสดงในหน้า "ข้อมูลเพิ่มเติม" (S9)

นิยาม
- "การใช้กลุ่ม G 1 ครั้ง" = การพ่น 1 ครั้ง (ทั้งสวน) ที่มีขวดใดขวดหนึ่งมีสารอยู่ในกลุ่ม G ของ IRAC ถ้าถังเดียวมีสองขวดกลุ่มเดียวกันนับ 1 ครั้ง ขวดสารผสม (เช่น `thiamethoxam+lambda_cyhalothrin`) นับทุกกลุ่มของส่วนประกอบ ขวดที่ `counts_for_rotation = false` (ปุ๋ยทางใบ สารจับใบ ฮอร์โมน) ไม่นับ
- นับทุกครั้งที่พ่นไม่ว่าพ่นเพื่อศัตรูตัวไหน เพราะยาไปโดนแมลงทุกตัวในสวน
- **รุ่น** เป็นช่วงต่อกันยาวช่วงละ W วัน (ไม่ใช่หน้าต่างเลื่อน) เริ่มจาก "จุดตั้งต้น" ซึ่งคือเหตุการณ์แรกหลังช่วงเงียบ: วันเริ่มรุ่นจากสิ่งที่เจอ (`gen_start_on` หัวข้อ 2.2) หรือวันพ่นที่มียากลุ่ม IRAC ถ้าว่างเงียบ (ไม่มีทั้งการพ่นและสิ่งที่เจอ) เกิน 1 รุ่นเต็มหลังรุ่นสุดท้าย สายรุ่นจบ เหตุการณ์ถัดไปเริ่มสายใหม่
- สิ่งที่เจอใหม่ที่ `gen_start_on` อยู่หลังวันเริ่มรุ่นปัจจุบัน ตัดรุ่นปัจจุบันให้จบวันก่อนหน้า แล้วเริ่มรุ่นใหม่ที่ `gen_start_on` (ระยะที่ลุงเห็นบอกว่ารุ่นใหม่เริ่มแล้ว) ถ้าอยู่ก่อนหรือตรงวันเริ่มรุ่นปัจจุบัน ไม่เปลี่ยนสายรุ่น
- **เพดานต่อรุ่น** ของกลุ่ม G = 3 (`max_per_generation = 3` ค่าตั้งตามกติกากรมฯ ในหมายเหตุของ chili_thrips ใน pest_life_cycle.csv) ยกเว้นเมื่อการใช้กลุ่ม G ในรุ่นนั้นมีสารที่ `once_per_generation = 1` เพดานเป็น 1
- **การเว้น** (บนจอเรียก "งดใช้"): รุ่นใดที่การใช้กลุ่ม G ถึงเพดาน กลุ่ม G ห้ามใช้ตั้งแต่ครั้งถัดไปในรุ่นนั้นจนถึงวันสุดท้ายของรุ่น + W วัน (เว้นเต็ม 1 รุ่น W วัน นับจากวันหลังรุ่นที่ใช้ครบ ไม่หดลงแม้มีสิ่งที่เจอใหม่มาตัดรุ่นระหว่างเว้น) ข้อนี้เป็นคำตัดสินเจ้าของ 11 ธ.ค. 2569 ข้อ 3: การสำรวจใหม่ไม่ลดช่วงงดใช้
- ถ้าลุงฝืนใช้กลุ่ม G ในรุ่นที่ต้องเว้น ครั้งนั้นนับเป็นการใช้ของรุ่นนั้นตามปกติ ถ้าถึงเพดานอีก ก็ต้องเว้นรุ่นถัดไปอีก

```
MAX_PER_GEN = 3

function generations(W, observationsOfTarget, sprays, today):
    events = sorted by date:
        (s.sprayed_on, "spray")   for s in sprays if not s.deleted and s มีขวดที่ counts_for_rotation และมีกลุ่ม IRAC
        (o.gen_start_on, "obs")   for o in observationsOfTarget if not o.deleted
    gens = []                                        # แต่ละรุ่น {start, end}, end = start + W - 1
    for (d, kind) in events:
        if gens empty or d > gens.last.end + W:      # ยังไม่มีสาย หรือเงียบเกิน 1 รุ่นเต็ม
            gens.append({start: d, end: d + W - 1}); continue
        while d > gens.last.end:                     # ต่อรุ่นถัดไปให้ถึงวัน d
            s = gens.last.end + 1; gens.append({start: s, end: s + W - 1})
        if kind == "obs" and d > gens.last.start:    # ระยะที่เห็นบอกว่ารุ่นใหม่เริ่มแล้ว
            gens.last.end = d - 1
            gens.append({start: d, end: d + W - 1})
    # ต่อรุ่นให้ถึงวันนี้ ถ้ายังไม่เงียบเกิน 1 รุ่น
    while gens not empty and today > gens.last.end and today <= gens.last.end + W:
        s = gens.last.end + 1; gens.append({start: s, end: s + W - 1})
    return gens

function limitFor(G, uses):
    if any(ai.once_per_generation == 1 for u in uses for ai in u.ais_in_group(G)): return 1
    return MAX_PER_GEN

function insectGroupStatus(G, W, observationsOfTarget, today, sprays):
    gens = generations(W, observationsOfTarget, sprays, today)
    restUntil = null; fullGen = null
    for g in gens:
        uses = [s for s in sprays if not s.deleted and g.start <= s.sprayed_on <= g.end
                and any(item.counts_for_rotation and G in item.mainGroups(IRAC))]
        lim = limitFor(G, uses)
        if len(uses) >= lim:
            r = g.end + W days                       # เว้นทั้งรุ่นถัดไป
            if restUntil == null or r > restUntil: restUntil = r; fullGen = g
    cur = g in gens where g.start <= today <= g.end   # อาจไม่มี (ยังไม่เริ่มสาย หรือเงียบนานแล้ว)
    if restUntil != null and today <= restUntil:
        return RESTING(until = restUntil, freeOn = restUntil + 1 day,
                       fullGen = fullGen, restGen = {start: fullGen.end + 1, end: restUntil})
    used = uses of G in cur (0 ถ้าไม่มี cur)
    return USABLE(used, limit = limitFor(G, uses in cur), genEnd = cur.end หรือ null)

function bottleCheck(bottle, G, status):            # ตอนลุงเลือกขวดใน S3
    if status is RESTING: warn ส้ม "งดใช้ ใช้สารกลุ่มนี้ครบ 3 ครั้งในรุ่นปัจจุบันแล้ว งดใช้ถึง <until> ใช้ได้อีกครั้งตั้งแต่ <freeOn>"
    lim = 1 if any(ai.once_per_generation == 1 for ai in bottle.ais_in_group(G)) else status.limit
    if status is USABLE and status.used >= lim: warn ส้ม "สารกลุ่ม G ใช้ได้ 1 ครั้งต่อรุ่น รุ่นปัจจุบันใช้แล้ว"

function nextGroupsForPest(target, today):
    (W, est, src) = windowFor(target.type, target.visual_group, target.pest_id)
    obs = observations ที่ตรงกับ target (ชนิดเดียวกัน หรือกลุ่ม/ประเภทเดียวกัน)
    # กลุ่มที่แนะนำ = กลุ่มของสารใน recommendation ของชนิดนั้น
    #   ถ้าเลือกระดับกลุ่ม/ประเภท ใช้รวมของทุกชนิดในกลุ่มนั้น และติดป้าย
    #   "คำแนะนำนี้มาจาก <ชนิด> ใช้กับชนิดอื่นในกลุ่มเป็นการอนุมาน" ตาม notes ใน pests.csv
    groups = unique IRAC groups of recommendation.ai_ids for pests in target
    for G in groups:
        st = insectGroupStatus(G, W, obs, today, sprays)
        bottles = farm_products ที่มีสารกลุ่ม G       # ขวดที่ลุงมีอยู่แล้ว ขึ้นก่อน
        show(G, st, bottles, W, est)
    # กลุ่มที่ลุงใช้ไปแล้วแต่ไม่อยู่ในคำแนะนำของศัตรูตัวนี้ แสดงแยกว่า "ไม่อยู่ในคำแนะนำของกรมวิชาการเกษตรสำหรับ <ศัตรูพืช>"
```
- **เพดานต่อ 365 วันรายสาร (คำตัดสิน Q27)**: เฮกซีไทอะซอกซ์ใช้ได้ไม่เกิน 1 ครั้งต่อรุ่น (`once_per_generation = 1` มีแล้ว) **และ** ไม่เกิน 2 ครั้งใน 365 วันย้อนหลัง ค่า 2 อ่านจาก `max_per_year` ของ active_ingredients.csv (นับย้อนหลัง 365 วัน) ไม่ฝังในโค้ด ข้อมูลมีสถานะ "แหล่งข้อมูลขัดแย้งกัน" หน้า S9 ของสารนี้ต้องแสดง "(ข้อมูลยังไม่ยืนยัน)" ต่อท้ายเพดานต่อปี นับเป็นรายสาร ไม่ใช่รายกลุ่ม (สารอื่นในกลุ่ม 10 ไม่ถูกนับ) ตรวจหลัง `insectGroupStatus`:
  ```
  function aiYearStatus(ai, today, sprays):
      cap = active_ingredient[ai].max_per_year      # ว่าง = ไม่มีเพดาน
      if cap == null: return OK
      uses = sorted asc [s.sprayed_on for s in sprays if not s.deleted and ai in s.ai_ids
                          and s.sprayed_on > today - 365 days]
      if len(uses) >= cap: return RESTING_YEAR(freeOn = uses[len(uses) - cap] + 365 days)
      return OK(used = len(uses), cap)
  ```
  จอ: ป้ายส้ม "งดใช้ถึง <freeOn − 1 วัน>" กดขยาย "เฮกซีไทอะซอกซ์ใช้ได้ไม่เกิน 2 ครั้งต่อปี ใช้แล้ว 2 ครั้ง ใช้ได้อีกครั้งตั้งแต่ <freeOn>" สารที่ `max_per_year` ว่าง แอปไม่บังคับข้อนี้และไม่เดาค่า
- กลุ่มเดียวกันเทียบด้วย **รหัสกลุ่มหลัก** (`moa_group_code`) ไม่ใช่กลุ่มย่อย ตามคำอธิบาย moa_groups.csv
- ศัตรูหลายตัวพร้อมกัน: คำนวณแยกต่อตัว แล้วกลุ่ม G ใช้ได้เมื่อ "ใช้ได้" กับทุกตัวที่เลือก ถ้าพักสำหรับตัวใดตัวหนึ่ง วันใช้ได้คือวันที่ช้าที่สุด
- ไม่มีศัตรูที่เปิดอยู่และลุงไม่ได้เลือก: แสดงเฉพาะสถานะของกลุ่มที่เคยพ่นภายใน 30 วันโดยใช้ W ต่ำสุดของประเภทนั้นและไม่มีสิ่งที่เจอ (สายรุ่นตั้งต้นจากวันพ่น) ไม่ใช่คำแนะนำ เป็นแค่ข้อมูลว่ากลุ่มไหนเพิ่งใช้หรือต้องเว้น
- คำบนจอ (ตาม mockup S3 S8): "รุ่นปัจจุบัน <วันเริ่ม>–<วันสุดท้าย> · วงจรชีวิต W วัน" "[ใช้ได้] สารกลุ่ม 2 ใช้แล้ว 0/3 ครั้ง" "[งดใช้] สารกลุ่ม 4 ใช้ครบ 3 ครั้งในรุ่นก่อนหน้าแล้ว งดใช้ตลอดรุ่นนี้ (<วันเริ่ม>–<วันจบ>) ใช้ได้อีกครั้งตั้งแต่ <วันที่>" (ถ้ายังอยู่ในรุ่นที่ใช้ครบ: "ใช้ครบ 3 ครั้งในรุ่นปัจจุบันแล้ว งดใช้ถึง ... ใช้ได้อีกครั้งตั้งแต่ ...") สารที่ `once_per_generation = 1` ขึ้น "สารกลุ่ม 10 ใช้ได้ 1 ครั้งต่อรุ่น" ไม่มีคำว่า IRAC

### 2.4 ฟีเจอร์ 2 ฝั่งโรค: ช่วงเสี่ยง + จำนวนครั้งที่พ่นติดกัน

นิยาม
- "การพ่นยากันรา" = การพ่นที่มีขวดใดมีสารระบบ FRAC (รวมกลุ่ม M) การพ่นที่มีแต่ยาฆ่าแมลงไม่นับและไม่ตัดลำดับ การทาแผล (`method = "wound_paint"`) นับด้วย เพราะเป็นการใช้สารกลุ่มเดียวกัน (เลือกทางที่สลับกลุ่มเร็วกว่า ตามหลักของเจ้าของ)
- **จุลินทรีย์ (คำตัดสิน Q17)**: สารที่อยู่ในแถว `role = supplementary` ของ rotation_sequences.csv (ตอนนี้ไตรโคเดอร์มาและบาซิลลัส ซับทิลิส กลุ่ม BM 02 ของรากเน่าโคนเน่า) ไม่นับและไม่ตัดลำดับ "พ่นติดกัน" เหมือนการพ่นที่มีแต่ยาฆ่าแมลง จอแสดง "ใช้เสริมได้ต่อเนื่อง" ไม่มีป้ายงดใช้ (ถ้าถังเดียวมีจุลินทรีย์ผสมกับสารกำจัดแมลง คำเตือนผสมในหัวข้อ 3.3 ยังทำงาน)
- "พ่นติดกัน" ของกลุ่ม G = นับย้อนจากการพ่นยากันราครั้งล่าสุด ว่ามีกลุ่ม G ติดต่อกันกี่ครั้ง จนเจอครั้งที่ไม่มี G
- `max_consecutive` และ `max_per_year_low` ของกลุ่ม G = ค่าต่ำสุดของแถวใน disease_rules.csv ที่ตรงกับโรคที่ลุงเลือก (ถ้าไม่ได้เลือกโรค ใช้ค่าต่ำสุดของทุกแถวที่มีกลุ่ม G) ค่าว่าง = ไม่มีเพดาน
- "ต่อปี" ใช้ 365 วันย้อนหลังจากวันนี้ (ไม่ใช่ปีปฏิทิน เพื่อไม่ให้รีเซ็ตทุก 1 ม.ค.) ตามคำตัดสินเจ้าของข้อ 5 (9 ธ.ค. 2569)

```
function diseaseGroupStatus(G, diseases, today, sprays):
    fungSprays = sorted(desc by date, [s for s in sprays if not s.deleted and hasFRAC(s)])
    consec = 0
    for s in fungSprays:
        if G in FRACgroups(s): consec += 1 else: break
    perYear = count(s in fungSprays if G in FRACgroups(s) and s.sprayed_on > today - 365 days)
    rows = disease_rule where frac_group == G and (diseases empty or disease_id in diseases)
    maxC = min(r.max_consecutive for r in rows if not empty)   # อาจไม่มี
    maxY = min(r.max_per_year_low for r in rows if not empty)
    if maxY and perYear >= maxY:
        oldest = the (perYear - maxY + 1)-th oldest use within 365 days
        return RESTING_YEAR(freeOn = oldest + 365 days)
    if maxC and consec >= maxC:
        return NEED_OTHER_GROUP_FIRST                          # จอ: "[ต้องสลับกลุ่ม] สารกลุ่ม G ต้องใช้สารกำจัดเชื้อรากลุ่มอื่นคั่น 1 ครั้งก่อน"
    return USABLE(consec, maxC, perYear, maxY, messages = r.app_message_th ที่ไม่ว่าง)

function riskNow(today):
    m = month(today)
    return [d for d in diseases if bit(m) in disease_rule[d].risk_months]
    # "ไม่อยู่ในปฏิทินรายเดือน" = ไม่มีข้อมูลช่วงเสี่ยง แสดงตามนั้น ไม่ถือว่าไม่เสี่ยง
    # ช่วงข้ามปี เช่น "พ.ย.-มิ.ย." แปลงเป็น พ.ย. ธ.ค. ม.ค. ... มิ.ย.
```
- หน้าจอฝั่งโรคแสดง (1) โรคที่อยู่ในช่วงเสี่ยงของเดือนนี้ตามปฏิทินภาคตะวันออก (2) สำหรับโรคที่ลุงเลือกหรือที่เสี่ยงเดือนนี้ กลุ่มสารที่มีคำแนะนำ พร้อมสถานะ [ใช้ได้] / [ต้องสลับกลุ่ม] / [งดใช้] ถึงวันที่ (คำตาม mockup S8)
- เมื่อลุงเลือกขวดที่อยู่กลุ่มที่มี `app_message_th` (ตอนนี้มีเฉพาะกลุ่มของเมทาแลกซิล) แสดงข้อความนั้นทุกครั้ง
- `crop_basis` ของทุกแถวบอกว่าไม่ใช่ค่าที่ทดสอบในทุเรียน หน้า "ข้อมูลเพิ่มเติม" ต้องแสดงข้อนี้

### 2.5 คำเตือนอื่นตอนเลือกขวด (ไม่บล็อกการบันทึก)

```
for item in spray.items:
    for ai in item.ai_ids:
        a = active_ingredient[ai]
        if a.thai_status == "ห้ามใช้":
            warnRed("[ห้ามใช้] <ชื่อสาร> เป็นสารห้ามใช้ตามกฎหมาย ระบบบันทึกให้ได้ แต่ไม่ควรใช้อีก")   # แถบแดงเต็มกว้าง
        elif a.thai_status == "ไม่มีทะเบียนที่ใช้ได้":
            warnOrange("<ชื่อสาร> ไม่มีทะเบียนที่ใช้ได้แล้ว ระบบบันทึกให้ได้ แต่ควรเลิกใช้")
        if a.bee_toxicity == "high":                 # moderate / low ไม่เตือน (Q43)
            unverified = " (ข้อมูลยังไม่ยืนยัน)" if a.bee_verified != 1 else ""
            if spray.sprayed_on in any(farm.flowering_periods):     # คำตัดสิน Q30
                warnRedBanner("สารนี้มีพิษต่อผึ้ง ควรพ่นช่วงเย็นหลังผึ้งกลับรัง" + unverified)
            else:
                warnIcon(ผึ้ง, "อันตรายต่อผึ้ง ห้ามพ่นช่วงดอกบาน" + unverified)   # บรรทัดไอคอนตาม mockup S3
    if item.ref_product and item.ref_product.registration_expiry < today:
        warnOrange("ทะเบียนผลิตภัณฑ์นี้หมดอายุแล้วเมื่อ <วันที่>")
    if item.status == "need_ingredient":
        warn("รอระบุสารออกฤทธิ์: ระบบยังไม่ทราบกลุ่มสารของผลิตภัณฑ์นี้ จึงยังไม่นับรวมในการสลับกลุ่มสาร")
            # แตะคำเตือนนี้แล้วไปหน้า "ผลิตภัณฑ์ของฉัน" (S13) ที่รายการนั้น (คำตัดสิน 11 ธ.ค. ข้อ 4)
    bottleCheck(item, ...)                            # กลุ่มต้องเว้น / ใช้ได้ 1 ครั้งต่อรุ่น (หัวข้อ 2.3)
```
- คำตัดสินข้อ 6: สารห้ามใช้ตามกฎหมาย (เช่น คลอร์ไพริฟอส) บันทึกได้ ไม่บล็อก แต่คำเตือนเป็นสีแดงชัดเจน มีป้าย [ห้ามใช้] คำว่า "ห้ามใช้ตามกฎหมาย" และกล่องยืนยันตอนกดบันทึกเป็นสีแดง เก็บใน `warnings_shown` ประเภท `banned`
- **คำตัดสิน Q30 ช่วงดอกบาน + สารพิษต่อผึ้ง**: แถบแดงเต็มกว้าง 1 บรรทัด "สารนี้มีพิษต่อผึ้ง ควรพ่นช่วงเย็นหลังผึ้งกลับรัง" **เตือนเท่านั้น ไม่ห้ามบันทึก** ไม่นับเป็นคำเตือนที่ต้องยืนยันใน S3x (กล่องยืนยันมีเฉพาะงดใช้และห้ามใช้) แต่เก็บใน `warnings_shown` ประเภท `bee_flowering` แอปรู้ว่าเป็นช่วงดอกบานจาก `farms.flowering_periods` ที่ผู้ใช้ตั้งเองใน S17 (แอปไม่คำนวณระยะดอก ระยะดอกผลอยู่นอกขอบเขตรุ่นแรก) ถ้ายังไม่ได้ตั้งช่วงดอกบาน ใช้บรรทัดไอคอนผึ้งตามปกติ
- คำตัดสินข้อ 7: สารที่ `bee_verified` ไม่ใช่ 1 ยังเตือนผึ้ง ต่อท้ายด้วยข้อความ "(ข้อมูลยังไม่ยืนยัน)" ตรงตัว ไม่ซ่อนคำเตือน จำนวนสารที่มีวงเล็บอ่านจากไฟล์ (ไฟล์ 11 ธ.ค. 2569 หลัง Q43: สาร `high` เกือบทั้งหมดเป็น `bee_verified = 1` แล้ว)

### 2.6 ตัวอย่างจริง (ก): เพลี้ยไฟ ลุงพ่นอิมิดาโคลพริด 3 ครั้งใน 10 วัน

ข้อมูลจากไฟล์
- ลุงเลือก "แมลง > เพลี้ยไฟ" (ระดับกลุ่ม) ชนิดในกลุ่มเพลี้ยไฟใน pests.csv มี 6 ชนิด (chili_thrips, flower_thrips_frankliniella, bean_flower_thrips, thrips_coloratus, hawaiian_flower_thrips, melon_thrips) ทุกชนิดมีแถว `is_app_value = 1` ค่า `rotation_window_days = 14` และ `is_estimate` ว่าง → **W = 14 วัน ไม่ใช่ค่าประมาณ** (ที่มา: กรมวิชาการเกษตร 2566 กำหนดวงจรเพลี้ยไฟเฉลี่ย 14 วัน)
- อิมิดาโคลพริดใน active_ingredients.csv: IRAC กลุ่ม 4 (กลุ่มย่อย 4A) สถานะ "ใช้ได้" ข้อควรระวัง "มีพิษร้ายแรงต่อผึ้ง (กรมวิชาการเกษตร 2566) หลีกเลี่ยงการพ่นช่วงดอกบาน" `bee_toxicity = high` `bee_verified = 1` `once_per_generation` ว่าง (เพดาน 3) `rainfast_hours = 24`
- ฟิโพรนิล: IRAC กลุ่ม 2 `bee_toxicity = high` `bee_verified = 0`
- คำแนะนำสำหรับเพลี้ยไฟใน recommendations.csv มีเฉพาะ chili_thrips: อิมิดาโคลพริด (กลุ่ม 4) และฟิโพรนิล (กลุ่ม 2) ทั้งสองแถว `phi_days` ว่าง

การพ่น (สมมติวันที่): 28 พ.ย. 2569, 2 ธ.ค. 2569, 7 ธ.ค. 2569 ทุกครั้งมีขวดอิมิดาโคลพริด (เช่น ทริปโมดา 70% WG) ช่วงห่างครั้งแรกถึงครั้งที่สาม 9 วัน วันนี้ 9 ธ.ค. 2569 ลุงไม่ได้บันทึก "เจออะไรในสวน" ไว้ (เลือกเพลี้ยไฟในหน้า S8 เท่านั้น) สายรุ่นจึงตั้งต้นจากวันพ่น

คำนวณทีละขั้นด้วย `generations()` และ `insectGroupStatus()` (หัวข้อ 2.3) W = 14
1. เหตุการณ์เรียงวัน: พ่น 28 พ.ย. / พ่น 2 ธ.ค. / พ่น 7 ธ.ค. (ไม่มีสิ่งที่เจอ)
2. 28 พ.ย.: ยังไม่มีสายรุ่น → **รุ่นที่ 1 เริ่ม 28 พ.ย. จบ 28 พ.ย. + 13 วัน = 11 ธ.ค. 2569** (28 29 30 พ.ย. = 3 วัน + 1-11 ธ.ค. = 11 วัน รวม 14 วัน)
3. 2 ธ.ค. และ 7 ธ.ค. ไม่เกิน 11 ธ.ค. → อยู่ในรุ่นที่ 1 ไม่ต้องต่อรุ่น
4. วันนี้ 9 ธ.ค. ไม่เกิน 11 ธ.ค. → รุ่นปัจจุบันคือรุ่นที่ 1
5. นับกลุ่ม 4 ในแต่ละรุ่น

| รุ่น | วันเริ่ม | วันจบ | ครั้งที่นับกลุ่ม 4 | เพดาน | ผล |
|---|---|---|---|---|---|
| 1 | 28 พ.ย. 2569 | 11 ธ.ค. 2569 | 28 พ.ย., 2 ธ.ค., 7 ธ.ค. = 3 ครั้ง | 3 | ถึงเพดาน |
| 2 (รุ่นที่ต้องเว้น) | 12 ธ.ค. 2569 | 25 ธ.ค. 2569 (11 ธ.ค. + 14 วัน) | 0 | ห้ามใช้กลุ่ม 4 | เว้น |
| 3 | 26 ธ.ค. 2569 | 8 ม.ค. 2570 | - | 3 | ใช้ได้ |

6. restUntil = วันจบรุ่นที่ 1 + 14 วัน = 11 ธ.ค. + 14 = 25 ธ.ค. 2569 วันนี้ 9 ธ.ค. ≤ 25 ธ.ค. → ต้องเว้น **ใช้กลุ่ม 4 ได้อีกตั้งแต่ 26 ธ.ค. 2569** (= 28 พ.ย. + 28 วัน ตรงกับผลที่คาด)
7. `once_per_generation` ของอิมิดาโคลพริดว่าง เพดานจึงเป็น 3 ตามขั้น 5
8. ตรวจขอบ: วันที่ 25 ธ.ค. ยังอยู่ในรุ่นที่ 2 → เว้น / วันที่ 26 ธ.ค. ถ้าไม่มีการพ่นหรือสิ่งที่เจอเลยตั้งแต่ 8 ธ.ค. สายรุ่นเดิมเงียบเกิน 1 รุ่น (26 ธ.ค. > 11 ธ.ค. + 14) การพ่นวันที่ 26 ธ.ค. เริ่มสายใหม่ กลุ่ม 4 ใช้ไป 0 จาก 3 ถ้ามีการพ่นกลุ่มอื่นในรุ่นที่ 2 สายรุ่นต่อเป็นรุ่นที่ 3 (26 ธ.ค.-8 ม.ค.) ผลเหมือนกันคือกลุ่ม 4 ใช้ได้

คำนวณกลุ่ม 2: รุ่นที่ 1 ใช้ 0 ครั้ง ไม่มีรุ่นใดถึงเพดาน → ใช้ได้ ใช้ไป 0 จาก 3 ในรุ่นนี้ (รุ่นนี้นับถึง 11 ธ.ค.)

สิ่งที่ลุงเห็นในหน้าคำแนะนำกลุ่มสาร (S8) วันที่ 9 ธ.ค.
```
เพลี้ยไฟ
รุ่นปัจจุบัน 28 พ.ย.–11 ธ.ค. · วงจรชีวิต 14 วัน
[งดใช้]  สารกลุ่ม 4  (อิมิดาโคลพริด)
         ใช้ครบ 3 ครั้งในรุ่นปัจจุบันแล้ว
         งดใช้ถึง 25 ธ.ค. (ตลอดรุ่นถัดไป 12–25 ธ.ค.)
         ใช้ได้อีกครั้งตั้งแต่ 26 ธ.ค. 2569
[ใช้ได้] สารกลุ่ม 2  (ฟิโพรนิล)  ใช้แล้ว 0/3 ครั้ง
         ผลิตภัณฑ์ของฉันในกลุ่มนี้: ยังไม่มี · ดูผลิตภัณฑ์ที่มีจำหน่าย
         เป็นพิษร้ายแรงต่อผึ้ง ห้ามพ่นในช่วงดอกบาน (ข้อมูลยังไม่ยืนยัน)
คำแนะนำนี้มาจากเพลี้ยไฟพริก ใช้กับชนิดอื่นในกลุ่มเป็นการอนุมาน
ข้อมูลเพิ่มเติม
ข้อมูลในแอปใช้ประกอบการตัดสินใจเท่านั้น โปรดปฏิบัติตามฉลากและคำแนะนำของเจ้าหน้าที่เกษตร
```
ถ้าลุงยังเลือกผลิตภัณฑ์อิมิดาโคลพริดในวันที่ 9 ธ.ค. หรือวันใดก่อน 26 ธ.ค. แอปขึ้นคำเตือนสีส้ม "งดใช้ ใช้สารกลุ่มนี้ครบ 3 ครั้งในรุ่นปัจจุบันแล้ว งดใช้ถึง 25 ธ.ค. ใช้ได้อีกครั้งตั้งแต่ 26 ธ.ค." ตอนกดบันทึกขึ้นกล่อง "มีคำเตือน 1 รายการ" พร้อมปุ่ม "เปลี่ยนผลิตภัณฑ์" และ "ยืนยันการบันทึก" แอปไม่บล็อก และเก็บคำเตือนนี้ไว้ใน `warnings_shown`

ตัวอย่างนี้เป็น unit test ของช่วง 2: ต้องได้ รุ่นที่ 1 = 28 พ.ย.-11 ธ.ค., ใช้ 3 ครั้ง, เว้นถึง 25 ธ.ค., ใช้ได้ 26 ธ.ค.

### 2.7 ตัวอย่างจริง (ข): ลุงเห็นแค่ "ไร" ไม่รู้ชนิด

ข้อมูลจากไฟล์
- ลุงเลือก "ไร > ไม่ทราบชนิด" ติ๊ก "ไม่ทราบระยะ" แนบรูป 1 รูป วันที่ 3 ธ.ค. 2569
- ไรใน pests.csv มี 3 ชนิด ทั้งหมด `visual_group = ไรแดง`: african_red_mite, red_mite_oligonychus, fiji_spider_mite ทุกชนิด `rotation_window_days = 14` `is_estimate` ว่าง → ค่าสั้นสุด = **14 วัน** ไม่ใช่ค่าประมาณ ค่ามาจาก african_red_mite (กรมวิชาการเกษตร 2566 กำหนดชั่วอายุไรแดงและไรขาวประมาณ 14 วัน) สองชนิดหลังใช้ค่าไรแดงของกรมฯ โดยอนุมานตาม notes
- คำแนะนำสำหรับไรมีเฉพาะ african_red_mite: โพรพาร์ไกต์ (กลุ่ม 12) อะมิทราซ (กลุ่ม 19) เฮกซีไทอะซอกซ์ (กลุ่ม 10)

คำนวณ (สมมติว่าการพ่นที่มียากลุ่ม IRAC มีแค่โพรพาร์ไกต์ 4 ธ.ค. ไม่รวมการพ่นของตัวอย่าง ก)
- "ไม่ทราบระยะ" → นับเต็มรุ่นจากวันที่พบ (`stage_offset_days = null`) → รุ่นเริ่ม 3 ธ.ค. วันจบรุ่น = 3 ธ.ค. + 14 = 17 ธ.ค. (วันแรกของรุ่นถัดไป) → **รุ่นนี้นับถึง 16 ธ.ค. 2569** แอปตั้งเตือนวันดูผล 16 ธ.ค. (ถ้าลุงเลือกระยะ ค่าของ african_red_mite คือ ไข่ 0 / ตัวอ่อน 4 / ตัวเต็มวัย 9 เช่น เห็นตัวเต็มวัย 3 ธ.ค. → รุ่นถัดไปเริ่ม 3 ธ.ค. + (14 − 9) = 8 ธ.ค. รุ่นนี้นับถึง 7 ธ.ค.)
- สายรุ่น: สิ่งที่เจอ 3 ธ.ค. ตั้งต้นรุ่นที่ 1 = 3-16 ธ.ค. การพ่น 4 ธ.ค. อยู่ในรุ่นที่ 1 วันนี้ 9 ธ.ค. อยู่ในรุ่นที่ 1
- โพรพาร์ไกต์ `once_per_generation` ว่าง → เพดาน 3 กลุ่ม 12 ใช้ 1 ครั้งในรุ่นที่ 1 เหลือ 2 / กลุ่ม 19 และกลุ่ม 10 ใช้ 0 ครั้ง
- เฮกซีไทอะซอกซ์ (กลุ่ม 10) `once_per_generation = 1` สารเดียวในไฟล์ จอติดป้าย "สารกลุ่ม 10 ใช้ได้ 1 ครั้งต่อรุ่น" ถ้าสมมติว่าลุงพ่นเฮกซีไทอะซอกซ์ 4 ธ.ค. แทน: เพดานกลุ่ม 10 ในรุ่นที่ 1 = 1 ถึงเพดานแล้ว → เว้นถึง 16 ธ.ค. + 14 = 30 ธ.ค. 2569 ใช้ได้อีก 31 ธ.ค. 2569 จอเป็น "[งดใช้] สารกลุ่ม 10 ใช้ได้ 1 ครั้งต่อรุ่น ใช้แล้ว 4 ธ.ค. งดใช้ถึง 30 ธ.ค. 2569 ใช้ได้อีกครั้งตั้งแต่ 31 ธ.ค. 2569"

สิ่งที่ลุงเห็นในหน้าคำแนะนำกลุ่มสาร (S8)
```
ไร (ไม่ระบุชนิด)  พบเมื่อ 3 ธ.ค. 2569
รุ่นปัจจุบันสิ้นสุด 16 ธ.ค. · วงจรชีวิต 14 วัน (ใช้รุ่นที่สั้นที่สุดของไร)
[ใช้ได้] สารกลุ่ม 12 (โพรพาร์ไกต์)     ใช้แล้ว 1/3 ครั้ง
[ใช้ได้] สารกลุ่ม 19 (อะมิทราซ)       ใช้แล้ว 0/3 ครั้ง
[ใช้ได้] สารกลุ่ม 10 (เฮกซีไทอะซอกซ์)  ใช้ได้ 1 ครั้งต่อรุ่น
         เมื่อใช้แล้วต้องงดใช้ตลอดรุ่นถัดไป
คำแนะนำนี้มาจากไรแดงแอฟริกัน ใช้กับชนิดอื่นในกลุ่มเป็นการอนุมาน
ข้อมูลเพิ่มเติม
ข้อมูลในแอปใช้ประกอบการตัดสินใจเท่านั้น โปรดปฏิบัติตามฉลากและคำแนะนำของเจ้าหน้าที่เกษตร
```
ข้อจำกัดที่ต้องบอก: หมายเหตุของ african_red_mite อ้างว่ากรมฯ ระบุไรสี่ขา 12 วัน แต่ไรสี่ขาไม่มีใน pests.csv ถ้าลุงเห็นไรที่ไม่ใช่ไรแดง ค่า 14 วันอาจยาวเกิน (ขอข้อมูลในหัวข้อ 7.2) ส่วน "สารฆ่าไรที่ออกฤทธิ์นานกว่าชั่วอายุขัยใช้ได้ 1 ครั้งต่อรอบ" แอปอ่านจากคอลัมน์ `once_per_generation` ของ active_ingredients.csv (หัวข้อ 2.3) ไม่กำหนดเองว่าสารใดออกฤทธิ์นาน

### 2.8 แผนสลับกลุ่มสารล่วงหน้า (S11 แท็บ "แผนสลับกลุ่มสาร") คำตัดสิน 11 ธ.ค. 2569 ข้อ 5

ขยายจาก "แนะนำเฉพาะครั้งถัดไป" (S8) เป็นแผนล่วงหน้า 3 รุ่นต่อศัตรูพืช ลำดับกลุ่มสารอ่านจาก `rotation_sequence` (rotation_sequences.csv ของ durian-expert) **แอปไม่เลือกหรือเรียงกลุ่มสารเอง** แอปทำแค่สองอย่าง: เดินตามลำดับ `step` ในไฟล์ และข้ามกลุ่มที่ถูกงดใช้ตามกติกาหัวข้อ 2.3 (แมลงและไร) หรือ 2.4 (โรค)

นิยามเพิ่ม
- **ช่วงงดใช้จริง** ของกลุ่ม G = ช่วงจากวันหลังการพ่นที่ทำให้ถึงเพดานในรุ่นหนึ่ง จนถึง `restUntil` ของรุ่นนั้น (หัวข้อ 2.3) คำนวณจากการพ่นที่บันทึกแล้วเท่านั้น รุ่นหนึ่งมีได้หลายช่วง
- **ข้อสมมติของแผน**: กลุ่มที่แผนแนะนำในรุ่นใด ถือว่าจะใช้จนครบเพดานในรุ่นนั้น จึงงดในรุ่นถัดไปของแผน แบบนี้แผนไม่แนะนำกลุ่มเดียวกันสองรุ่นติด และตรงกับกติกาแบบเข้ม **ใช้เฉพาะศัตรูพืชที่ไม่มีระยะห่าง** ศัตรูพืชที่มีวันพ่นในแผนใช้ข้อที่ปรับในหัวข้อ 2.9 (คำตัดสิน Q32: รุ่นที่ไม่มีวันพ่นกลุ่มนั้นในแผน นับเป็นช่วงเว้นของกลุ่มนั้น ไม่นับว่าใช้)
- **รุ่นปัจจุบัน**: ถ้ามีกลุ่มในลำดับที่ใช้ไปแล้วในรุ่นนี้และยังไม่ครบเพดาน แนะนำกลุ่มเดิมต่อ (ใช้กลุ่มเดียวตลอดรุ่นแล้วค่อยสลับ) ถ้าไม่มี ใช้ step ถัดไปตามลำดับ

```
HORIZON_GENERATIONS = 3          # ทางถอยถ้าไม่ทัน 9 ม.ค. 2570: ตั้งเป็น 2 (หัวข้อ 5) ค่าเดียว ไม่ต้องแก้ตรรกะ

function rotationSequenceFor(target):
    # ไฟล์จริงมี 2 ระดับ: pest_group (ชื่อกลุ่มที่ตาเห็น) และ disease (id โรค)
    if target.type == "โรค":
        if target.pest_id == ROOT_FOOT_ROT: return CALENDAR_ONLY       # หัวข้อ 2.10 ไม่อยู่ในแผนพ่น
        rows = rotation_sequence where target_type == "disease" and target_id == target.pest_id
    else:
        vg = target.visual_group ?? pest[target.pest_id].visual_group
        rows = rotation_sequence where target_type == "pest_group" and target_id == vg
        # ผู้ใช้รู้แค่ประเภท (เช่น "ไร"): ใช้กลุ่มเดียวของประเภทนั้นถ้ามีกลุ่มเดียว (ไร → ไรแดง) ไม่อย่างนั้นให้เลือกกลุ่มก่อน
    seq  = [r for r in rows if r.role == "rotation"] sorted by step
    supp = [r for r in rows if r.role == "supplementary"]           # แถวเสริม "ใช้เสริมได้ต่อเนื่อง"
    near = any(r.inferred_for_group == 1 for r in seq) or (target.pest_id != null and target.pest_id not in seq[0].basis_pest_ids)
    return (seq, supp, near)                                         # near = ป้าย "อ้างอิงจากชนิดใกล้เคียง"

function restIntervals(G, W, obs, sprays, today):
    # เหมือน insectGroupStatus (หัวข้อ 2.3) แต่คืนทุกช่วงงดใช้ ไม่ใช่แค่ช่วงล่าสุด
    out = []
    for g in generations(W, obs, sprays, today):
        uses = การพ่นในรุ่น g ที่มีกลุ่ม G (นับแบบหัวข้อ 2.3)
        lim = limitFor(G, uses)
        if len(uses) >= lim:
            out.append([uses[lim-1].sprayed_on + 1 day, g.end + W days])
    return out

function rotationPlan(target, horizonGenerations = HORIZON_GENERATIONS, today):
    r = rotationSequenceFor(target)
    if r == CALENDAR_ONLY: return CALENDAR_ONLY           # รากเน่าโคนเน่า: ไม่วาดแถว แสดงลิงก์ไปงานปฏิทิน
    (seq, supp, near) = r
    if seq empty: return NO_CHEMICAL_ADVICE               # 8 กลุ่ม: แสดง non_chemical_control ไม่วาดแผน (ดูข้างล่าง)
    groups = unique(seq.moa_group_code)
    singleGroup = len(groups) == 1                        # จอแสดงคำเตือน (ดูข้างล่าง)
    if target.type == "โรค": return diseasePlan(target, seq, horizonGenerations, today, singleGroup)

    (W, est, src) = windowFor(target.type, target.visual_group, target.pest_id)
    obs = observations ที่ตรงกับ target และไม่ถูกลบ
    gens = generations(W, obs, sprays, today)
    cur = g in gens where g.start <= today <= g.end
    if cur == null:                                       # ยังไม่มีสายรุ่น หรือเงียบเกิน 1 รุ่น
        cur = {start: today, end: today + W - 1, assumed: true}   # จอ: "เริ่มนับรุ่นจากวันนี้"
    planGens = [cur] + [รุ่นถัดไปทีละ W วันต่อจาก cur.end] จนครบ horizonGenerations รุ่น
    past = [g in gens where g.end < cur.start]            # แสดงเป็นแถบทึบ (พ่นแล้ว) ไม่วางแผน

    rest = {G: restIntervals(G, W, obs, sprays, today) for G in groups}
    prevIdx = ตำแหน่งใน seq ของกลุ่มที่ใช้มากที่สุดในรุ่นก่อน cur (null ถ้าไม่มีหรือไม่อยู่ใน seq)
    plan = []
    for k, g in enumerate(planGens):
        banned = {G for G in groups if any(iv overlaps [g.start, g.end] for iv in rest[G])}
        if k > 0 and plan[k-1].group != null: banned.add(plan[k-1].group)     # ข้อสมมติของแผน
        choice = null
        if k == 0:
            used = {G: จำนวนครั้งที่ใช้ G ใน cur for G in groups}
            keep = [G for G in groups if used[G] > 0 and G not in banned and used[G] < limitFor(G, ...)]
            if keep: choice = step แรกใน seq ที่ moa_group_code อยู่ใน keep
        if choice == null:
            startIdx = (prevIdx + 1) mod len(seq) if prevIdx != null else 0
            choice = seq[i] ตัวแรก ไล่ i = startIdx, startIdx+1, ... วนรอบ ที่ moa_group_code not in banned
        plan.append({gen: g, index: k, group: choice?.moa_group_code, step: choice,
                     banned: banned, used: (k == 0 ? used : {}), est: est})
        if choice != null: prevIdx = ตำแหน่งของ choice ใน seq
    return {W, est, past, plan, singleGroup}

function diseasePlan(target, seq, n, today, singleGroup):
    # โรคไม่มีรุ่น วางแผนเป็นรายครั้งตามกติกาพ่นติดต่อกันและต่อปี (หัวข้อ 2.4)
    past = การพ่นที่มีกลุ่ม FRAC ภายในช่วงกราฟ                  # จุดทึบ มีวันที่จริง
    sim = สำเนาของ sprays
    prevIdx = ตำแหน่งใน seq ของกลุ่ม FRAC ในการพ่นสารกำจัดเชื้อราครั้งล่าสุด (null ถ้าไม่มี)
    out = []
    for k in 1..n:
        startIdx = (prevIdx + 1) mod len(seq) if prevIdx != null else 0
        choice = seq[i] ตัวแรกแบบวนรอบจาก startIdx ที่ diseaseGroupStatus(G, [target.pest_id], today, sim) เป็น USABLE
        out.append({order: k, group: choice?.moa_group_code, step: choice})   # ไม่มีวันที่
        if choice != null:
            sim.append(การพ่นสมมติกลุ่ม choice ที่ today + k วัน)   # ใช้นับ "ติดต่อกัน" เท่านั้น ไม่แสดงวันที่นี้บนจอ
            prevIdx = ตำแหน่งของ choice ใน seq
    return {past, plan: out, singleGroup}
```

**วันพ่นในแผน (เพิ่มตามคำตัดสิน Q21–Q29)**: หลังได้กลุ่มของแต่ละรุ่น (แมลงและไร) หรือแต่ละครั้ง (โรค) แอปวางวันพ่นด้วย `planDates()` ในหัวข้อ 2.9 แผนจึงมีวันที่ทั้งแมลง ไร และโรค (เดิมโรคไม่มีวันที่) ถ้าศัตรูพืชนั้นไม่มีระยะห่าง (ไม่มีทั้งค่าตามเอกสารและค่าที่ตั้งเอง) แผนยังเลือกกลุ่มได้ แต่ไม่มีวันที่ การ์ดขึ้น "ไม่มีคำแนะนำระยะห่าง โปรดดูฉลาก" และไม่ไปปรากฏใน "แผนการพ่นที่เหลือ" ของ S18 และในปฏิทิน S20

**8 กลุ่มที่ไม่มีลำดับสาร (คำตัดสิน Q16)**: ตามไฟล์ตอนนี้คือ มอดเจาะลำต้น ด้วงกินใบ หนอนกินราก เพลี้ยอ่อน หนอนกินดอก หนอนบุ้ง หนอนร่าน หนอนกินใบ หนอนม้วนใบ (แอปหาเองจาก pests.csv ว่ากลุ่มใดไม่มีแถวใน rotation_sequences ไม่ฝังรายชื่อ) S8 และ S11 แสดงแถว 1 บรรทัด "ไม่มีคำแนะนำสาร" กดขยายเห็น `non_chemical_control` ของชนิดในกลุ่ม (ข้อความจาก pests.csv ไม่แต่งเพิ่ม ถ้าว่างขึ้น "โปรดปรึกษาเจ้าหน้าที่เกษตร") ไม่วาดแถบในกราฟ การนับรุ่นและการงดใช้จากการพ่นจริงยังทำงาน (ถ้าผู้ใช้พ่นสารใดไปแล้ว แถบทึบและแถบงดใช้ยังแสดง)

**ป้าย "อ้างอิงจากชนิดใกล้เคียง" (คำตัดสิน Q15)**: ขึ้นเมื่อ `near = true` คือแถวในลำดับมี `inferred_for_group = 1` หรือชนิดที่ผู้ใช้เลือกไม่อยู่ใน `basis_pest_ids` (เช่น เลือกเพลี้ยหอยเกล็ดมะพร้าว ลำดับมาจากเพลี้ยหอยเกล็ดทุเรียน) ป้ายเดียวกันใช้กับระยะห่างใน spray_intervals เมื่อเงื่อนไขเดียวกันเป็นจริง

**สารที่เลือกได้และสูตรผสม (คำตัดสิน Q13)**: step หนึ่งอาจมีหลายตัวเลือก (`;`) แอปแสดงเลขกลุ่มเป็นหลัก และใต้แถวที่กางแล้วแสดง "ผลิตภัณฑ์ของฉันในกลุ่มนี้" ก่อน แล้วจึงชื่อสารที่ให้เลือก ตัวเลือกที่เป็นสูตรผสม (`+`) แสดงชื่อสารต่อกันด้วย " + " และนับทุกกลุ่มของส่วนประกอบตามหัวข้อ 2.3

กติกาการแสดงผล
- `singleGroup` = ลำดับในไฟล์มีกลุ่มเดียว: ขึ้นคำเตือนสีส้มบนการ์ดของศัตรูพืชนั้น "มีกลุ่มสารแนะนำเพียงกลุ่มเดียว จึงสลับกลุ่มไม่ได้ โปรดปรึกษาเจ้าหน้าที่เกษตร" รุ่นที่กลุ่มนั้นถูกงดจะไม่มีแถบแนะนำ
- รุ่นที่ไม่มีกลุ่มใดใช้ได้ (`group = null`): ไม่มีแถบแนะนำ การ์ดเขียน "ไม่มีกลุ่มสารในลำดับที่ใช้ได้ในรุ่นนี้ โปรดปรึกษาเจ้าหน้าที่เกษตร"
- ศัตรูพืชหลายตัว: วางแผนแยกต่อตัว เพราะความยาวรุ่นต่างกัน ถ้ากลุ่มที่แนะนำของตัวหนึ่งตรงกับช่วงงดใช้จริงของอีกตัว (การพ่นโดนทุกตัวในสวน) การ์ดเขียนเพิ่ม "สารกลุ่ม G งดใช้สำหรับ <ศัตรูพืชอีกตัว> ถึง <วันที่>" แอปไม่รวมแผนเป็นแผนเดียว
- โรค: จุดในอนาคตวางตามวันที่จาก `planDates()` (หัวข้อ 2.9) โรคที่ไม่มีระยะห่างวางจุดเรียงหลังเส้น "วันนี้" ระยะเท่ากัน ไม่มีวันที่ เหมือนแบบเดิม
- ความยาวรุ่นที่เป็นค่าประมาณ: แถวกราฟและการ์ดมีป้าย "ค่าประมาณ"
- `reason_th`, `source_ids`, `verification_status` ของ step ที่แนะนำ แสดงในหน้าข้อมูลเพิ่มเติม (S9) เท่านั้น step ที่ `verification_status` ยังไม่ยืนยัน ขึ้น "(ข้อมูลยังไม่ยืนยัน)" ต่อท้ายเลขกลุ่มในการ์ด
- แผนเป็นตัวช่วย ไม่ใช่โปรแกรมพ่นสาร บอกกลุ่มสาร วันพ่นโดยประมาณ และจำนวนครั้งต่อรุ่นตามหัวข้อ 2.9 แต่ไม่บอกอัตราการใช้ (อัตราดูฉลาก) ท้ายแท็บมีลิงก์ "ข้อควรระวัง" (หัวข้อ 3.1)

unit test ของ `rotationPlan` ใช้ลำดับสมมติในไฟล์ทดสอบ (กลุ่ม A B C ไม่ใช่เลขกลุ่มจริง ไม่ฝังในแอป) กับการพ่นของตัวอย่าง (ก) หัวข้อ 2.6 W = 14 วันนี้ 9 ธ.ค. 2569 ลำดับ [A, B, C] การพ่นกลุ่ม A 28 พ.ย. 2 ธ.ค. 7 ธ.ค.
- รุ่น 28 พ.ย.–11 ธ.ค. (ปัจจุบัน): A ครบ 3/3 → งด A → แนะนำ B
- รุ่น 12–25 ธ.ค.: งด A (ช่วงงดใช้จริงถึง 25 ธ.ค.) และ B (ข้อสมมติ) → แนะนำ C
- รุ่น 26 ธ.ค.–8 ม.ค.: งด C → แนะนำ A (วนรอบ)
- ลำดับ [A] กลุ่มเดียว: `singleGroup = true` สองรุ่นแรกไม่มีแถบแนะนำ รุ่นที่ 3 แนะนำ A
- `horizonGenerations = 2` ได้ 2 รุ่นแรกเหมือนเดิม

### 2.9 ระยะห่างการพ่นและจำนวนครั้งต่อรุ่น (คำตัดสิน Q21–Q29, 11 ธ.ค. 2569)

ข้อมูลจาก spray_intervals.csv ทุกค่าที่ใช้คำนวณอ่านจากไฟล์ แอปไม่มีตัวเลขระยะห่างในโค้ด

**ลำดับการเลือกระยะห่าง `i`** (ค่าที่ผู้ใช้ตั้งชนะเสมอ ตั้งทับได้ทุกศัตรูพืช)
```
function intervalFor(target, option):          # option = ตัวเลือกสารของ step ที่แผนเลือก
    key = target_type + ":" + target_id         # เช่น "pest_group:เพลี้ยไฟ"
    if pest_settings[key] exists:
        return (pest_settings[key].interval_days, USER)          # ป้าย "ค่าที่ตั้งเอง"
    rows = spray_interval where (target_type, target_id) == key      # มีได้หลายแถว แยกตาม applies_to
    row = แถวแรกที่ every ai of option in row.applies_to_active_ingredient_ids
          ?? แถวที่ applies_to_active_ingredient_ids ว่าง (ใช้กับทุกสาร)
    if row and row.interval_basis == "source" and row.interval_days_min != null:
        return (row.interval_days_min, SOURCE)                   # ใช้ค่าต่ำสุดตามเอกสาร
    return (null, NONE)    # "ไม่มีคำแนะนำระยะห่าง โปรดดูฉลาก" (hint_interval_text_th แสดงใต้ช่องตั้งเองเท่านั้น ไม่คืนเป็นระยะห่าง)
```
- `interval_days_max` ไม่ใช้คำนวณ แสดงใน S9 เป็นช่วงตามเอกสาร เช่น "ตามเอกสาร 7–10 วัน" (ใช้ค่าต่ำ = สลับกลุ่มเร็วกว่า ตามหลักของเจ้าของ)
- **ราแป้ง (คำตัดสิน Q28 ไฟล์แก้ 11 ธ.ค.)**: ไฟล์มี 2 แถว กำมะถัน 7 วัน และเบโนมิล 10 วัน (แถวละ applies_to) สารอื่นขึ้น "ไม่มีคำแนะนำระยะห่าง โปรดดูฉลาก" และให้ผู้ใช้ตั้งเอง ไฟล์มี `applies_to_active_ingredient_ids = sulfur` ในแถวราแป้งแล้ว `intervalFor` จึงคืน 7 เฉพาะตัวเลือกที่เป็นกำมะถัน ไม่ฝังชื่อสารในโค้ด
- **เพลี้ยจักจั่น (คำตัดสิน Q29)**: ใช้ค่าเดียว 7 วันทุกกลุ่มสาร ไฟล์แก้เป็น 7/7 แล้ว ตรรกะข้างบนได้ 7 ตรงคำตัดสิน การแยกระยะตามกลุ่มสาร (4 = 7, 9 = 10, 16 = 10, 29 = 14 ในหมายเหตุของไฟล์) เลื่อนไปรุ่น 2 ความยาวรุ่นของเพลี้ยจักจั่นเป็นค่าประมาณ จอจึงมีป้าย "ค่าประมาณ"
- **เพลี้ยไก่แจ้ (คำตัดสิน Q22)**: 14 วัน (กรมฯ 2566) durian-expert กำลังแก้ไฟล์เป็น 14/14 แอปอ่านจากไฟล์ ไม่แก้ค่าเองในโค้ด ข้อตรวจของช่วง 2ข: ถ้าแถวนี้ยังเป็น 7 ให้ถือว่าข้อมูลยังไม่พร้อม
- **รากเน่าโคนเน่า**: ไม่ใช้ในแผนพ่น ใช้ `interval_days_min` (7) เป็นรอบงานปฏิทิน "ตรวจแผลและทาซ้ำ" (หัวข้อ 2.10)
- โรคที่ `interval_basis = user_setting` (ราสีชมพู ใบจุดสาหร่าย ราดำ กิ่งแห้ง ใบจุดโฟมอปซิส ตามไฟล์ตอนนี้) และกลุ่มที่ไม่มีแถว: "ไม่มีคำแนะนำระยะห่าง โปรดดูฉลาก" จนกว่าผู้ใช้ตั้งเอง จอตั้งค่าแสดงค่าจากพืชอื่นเป็นคำแนะนำใต้ช่อง (คำตัดสิน Q42 ดู S17) ค่านั้นไม่เข้า `intervalFor`

**จำนวนครั้งต่อรุ่น `n` (แมลงและไร)** แอปคำนวณ ไม่อ่านจากคอลัมน์ `sprays_per_outbreak_typical` เพราะคอลัมน์นั้นเป็นค่า "ต่อการระบาด" จากเอกสาร (คำตัดสิน Q24) แสดงใน S9 เป็น "ต่อการระบาด: 2–3 ครั้ง (ตามเอกสาร)" เท่านั้น
```
function perGeneration(W, i, option):
    n = min(3, floor(W / i))
    if any(active_ingredient[ai].once_per_generation == 1 for ai in option): n = min(n, 1)
    return max(n, 1)            # กันกรณี i > W (ไฟล์ตอนนี้ไม่มี) ให้วางได้อย่างน้อย 1 ครั้งในรุ่นที่มีวันพ่นตก
```

**วันพ่นในแผน**
```
function planDates(target, plan, today):
    (i, basis) = intervalFor(target, option ของรุ่นแรก)
    if i == null: return NO_DATES
    last  = วันพ่นล่าสุดที่มี target นี้ใน target_pest_ids (หรือ target_visual_group) ที่ไม่ถูกลบ
    first = max(today, last + i) if last else today
    dates = [first, first + i, first + 2i, ...] จนถึงวันสุดท้ายของรุ่นสุดท้ายในแผน
    for d in dates:
        g = รุ่นของแผนที่ d ตกอยู่ (หัวข้อ 2.8)
        G = กลุ่มที่แผนเลือกให้รุ่น g
        if ใช้ G ในรุ่น g ครบ perGeneration(W, i, option ของ G) แล้ว (นับการพ่นจริง + วันในแผนก่อนหน้า):
            G = step ถัดไปในลำดับที่ไม่ถูกงดในรุ่น g          # บังคับเปลี่ยนกลุ่ม (คำตัดสิน Q26)
            ถ้าไม่มี: วันนั้นไม่มีกลุ่ม "ไม่มีกลุ่มสารในลำดับที่ใช้ได้"
        ใส่ (d, G) ในแผน
    # โรค: first = max(today, วันพ่นสารกำจัดเชื้อราล่าสุดที่เป้าคือโรคนี้ + i) แล้วทุก i วัน 3 ครั้ง กลุ่มตาม diseasePlan
```
- ถ้า `i` สั้นกว่า `interval_days_lifecycle` (ตามไฟล์ตอนนี้: หนอนเจาะเมล็ด 7 < 10, เพลี้ยแป้ง 7 < 9, เพลี้ยหอย 7 < 12) ยังใช้ `i` ตามเอกสาร (คำตัดสิน Q26) ในหนึ่งรุ่นจึงอาจมีวันพ่นมากกว่า 3 วัน วันที่เกิน `n` ใช้ step ถัดไป ไม่ให้กลุ่มเดียวเกิน 3 ครั้งต่อรุ่น `interval_days_lifecycle` ใช้ตัดสินข้อนี้และแสดงใน S9 เท่านั้น ไม่ใช้เป็นระยะห่าง
- กลุ่มที่ถูกบังคับเปลี่ยนเข้ามากลางรุ่น ถือเป็นกลุ่มหลักของรุ่นถัดไปในแผน (ใช้ต่อจนครบเพดาน) ถ้าไม่ถูกงด
- **ปรับข้อสมมติของแผนในหัวข้อ 2.8 เมื่อมีวันพ่น (เจ้าของยืนยันแล้ว คำตัดสิน Q32)**: กลุ่มของรุ่น k ถูกงดในรุ่น k+1 เฉพาะเมื่อจำนวนครั้งจริง + วันในแผนของรุ่น k ถึงเพดาน (ตรงกับกติกาจริง) และรุ่นที่ไม่มีวันพ่นในแผนเลย ไม่นับว่าใช้กลุ่มนั้น รุ่นถัดไปเริ่มจากกลุ่มเดิม ศัตรูพืชที่ไม่มีระยะห่าง (`i` ว่าง) ใช้ข้อสมมติเดิม (unit test A B C ในหัวข้อ 2.8 คือกรณีนี้) ตรวจกับตัวอย่าง (ก): รุ่นปัจจุบัน 28 พ.ย.–11 ธ.ค. แนะนำกลุ่ม 2 แต่ไม่มีวันพ่นในรุ่นนี้ → รุ่น 12–25 ธ.ค. กลุ่ม 2 (14, 21 ธ.ค. = 2 ครั้ง ไม่ถึงเพดาน) → รุ่น 26 ธ.ค.–8 ม.ค. step ถัดไปคือกลุ่ม 4 ซึ่งพ้นช่วงงดใช้แล้ว ตรงกับ mockup S11
- เมื่อผู้ใช้ตอบติดตามผล "ไม่พบแล้ว" การสำรวจปิด ศัตรูพืชนั้นหายจากแผน วันพ่นที่เหลือหายจาก S18 S20 และการ์ดหน้าหลัก
- ศัตรูพืชหลายตัวที่วันพ่นใกล้กัน แอปไม่รวมวันให้ (ไม่เดาว่าพ่นถังเดียวกันได้) แต่ S18 และ S20 เรียงตามวันจึงเห็นว่าวันไหนชนกัน การ์ด "พ่นครั้งถัดไป" บนหน้าหลักแสดงวันที่เร็วที่สุด และรวมทุกศัตรูพืชที่มีวันพ่นภายใน 2 วันจากวันนั้น (ตาม mockup "เพลี้ยไฟ 2 · ใบจุด 3" เจ้าของยืนยันแล้ว คำตัดสิน Q35) ตัวเลข 2 วันเป็นค่าการแสดงผล ไม่ใช่ค่าวิชาการ เก็บเป็นค่าตั้งในโค้ดเดียว แก้ได้

ตัวอย่างจากไฟล์ (unit test ของช่วง 2ข ใช้ค่าจริงจาก reference.json ตอนรัน ถ้าไฟล์เปลี่ยน test ต้องอ่านค่าใหม่ ไม่ฝังตัวเลข)
| ศัตรูพืช | W (pest_life_cycle) | i (spray_intervals) | lifecycle | n = min(3, floor(W/i)) | หมายเหตุ |
|---|---|---|---|---|---|
| เพลี้ยไฟ | 14 | 7 | 5 | 2 | ตัวอย่าง (ก): พ่นล่าสุด 7 ธ.ค. → 14, 21 ธ.ค. กลุ่ม 2 (รุ่น 12–25 ธ.ค.) / 28 ธ.ค., 4 ม.ค. กลุ่ม 4 (รุ่น 26 ธ.ค.–8 ม.ค.) |
| เพลี้ยแป้ง | 27 | 7 | 9 | 3 | i < lifecycle: รุ่นหนึ่งมีวันพ่นได้ 4 วัน วันที่ 4 บังคับเปลี่ยนจาก step 1 (UNM) เป็น step 2 (กลุ่ม 1) |
| ไรแดง | 14 | 5 | 5 | 2 (กลุ่ม 10 = 1) | step 2 เฮกซีไทอะซอกซ์ `once_per_generation = 1` วันพ่นที่ 2 ในรุ่นเดียวกันบังคับเปลี่ยนเป็นกลุ่ม 19 และนับเพดาน 2 ครั้งต่อ 365 วัน |
| เพลี้ยไก่แจ้ | 19 | 14 | 7 | 1 | |
| เพลี้ยจักจั่น | 14 (ค่าประมาณ) | 7 | 5 | 2 | ป้าย "ค่าประมาณ" |
| หนอนเจาะผล | 23 | 20 | 10 | 1 | ลำดับมีกลุ่มเดียว (กลุ่ม 3) ขึ้นคำเตือนกลุ่มเดียว |

### 2.10 ปฏิทินงานสวน (S20) และงานตรวจแผลรากเน่าโคนเน่า (คำตัดสิน Q18, Q19, Q23)

ปฏิทินรวมรายการจาก 6 แหล่ง คำนวณตอนแสดงผล ไม่เก็บซ้ำ
| แหล่ง | สถานะในปฏิทิน | สี/ประเภท |
|---|---|---|
| `sprays` (ไม่ถูกลบ) | ทำแล้ว | พ่นสาร |
| วันพ่นในแผน (หัวข้อ 2.9) และแผนพ่นพรุ่งนี้ (`spray_plans`) | แผน | พ่นสาร |
| วันติดตามผลของการสำรวจที่เปิดอยู่ (`window_end_on`) | แผน | พ่นสาร (ข้อความ "ติดตามผล ...") |
| `calendar_entries` | ทำแล้ว / แผน | ให้น้ำ / ใส่ปุ๋ย / ตรวจแผล |
| `reminder_rules` ที่ `active` (วันถัด ๆ ไป = `start_on` + k × `every_days`) ที่ยังไม่มี `calendar_entries` วันเดียวกัน | แผน | ให้น้ำ / ใส่ปุ๋ย / ตรวจแผล |

- **ให้น้ำ / ใส่ปุ๋ย** (คำตัดสิน Q19): แอปไม่คำนวณ ปุ่ม "+ ให้น้ำ / ใส่ปุ๋ย" เปิดแผ่นเลื่อนจากล่าง: เลือก [ให้น้ำ] [ใส่ปุ๋ย] · วันที่ (ค่าเริ่มต้นวันนี้) · หมายเหตุสั้น (ไม่บังคับ) · สวิตช์ "เตือนทุก [ ] วัน เวลา [07:00]" กดบันทึก 1 ครั้ง ถ้าเปิดสวิตช์ สร้าง `reminder_rules` แตะรายการแผนในปฏิทินแล้วกด "ทำแล้ว" สร้าง `calendar_entries` สถานะ done ปุ๋ยในปฏิทินเป็นบันทึกเตือนความจำ ไม่นับในการสลับกลุ่มสารและไม่คิดเงิน (ปุ๋ยทางใบที่ผสมในถังพ่นยังบันทึกใน S3 ตามเดิม)
- **รากเน่าโคนเน่า** (คำตัดสิน Q23): ไม่อยู่ในแผนพ่น เมื่อบันทึกการสำรวจรากเน่าโคนเน่า หน้า S10 ขึ้นสวิตช์ "เตือนตรวจแผลและทาซ้ำทุก 7 วัน" (เปิดไว้แล้ว ตัวเลขมาจาก `interval_days_min` ของแถวนี้ใน spray_intervals) สร้าง `reminder_rules` kind `wound_check` ปฏิทินและแจ้งเตือนขึ้น "ตรวจแผลและทาซ้ำ" ทุกรอบ แตะแล้วมี 2 ปุ่ม: "บันทึกการทาแผล" (เปิด S3 โดยตั้ง `method = wound_paint` เป้า = รากเน่าโคนเน่า) และ "แผลแห้งแล้ว" (ปิดรอบเตือน และปิดการสำรวจเหมือนตอบ "ไม่พบแล้ว") สารที่ใช้ทาแผลดูได้ใน S8 ตามลำดับใน rotation_sequences.csv (กลุ่ม P 07 → 4 → M 01) และแถวเสริม "ใช้เสริมได้ต่อเนื่อง" สำหรับจุลินทรีย์ (role = supplementary) ข้อความของเมทาแลกซิลจาก disease_rules.csv (`app_message_th`) ยังขึ้นทุกครั้งที่เลือก
- **แจ้งเตือน**: ตั้งเฉพาะครั้งถัดไปของแต่ละรอบใน `flutter_local_notifications` (โหมดไม่ตรงเวลาเป๊ะ) ตั้งใหม่ทุกครั้งที่เปิดแอปและเมื่อกดทำแล้ว ไม่ตั้งล่วงหน้าเป็นร้อยรายการ
- **งานสัปดาห์นี้บนหน้าหลัก**: 3 รายการแรกจากแหล่งเดียวกัน ตั้งแต่วันนี้ถึง 6 วันข้างหน้า เรียงวัน กด "ปฏิทิน" ไป S20

---

## 3. หน้าจอ

### 3.1 กติกาที่ใช้ทุกหน้า
- ตัวอักษรเนื้อหาไม่เล็กกว่า 18 sp หัวข้อ 22 sp ขึ้นไป ปุ่มหลักสูงอย่างน้อย 56 dp เต็มความกว้าง อยู่ครึ่งล่างของจอ พื้นขาว ตัวหนังสือดำ ใช้แบบอักษรไทยที่มีหัว (เช่น Sarabun) อ่านง่ายกลางแดด
- สถานะใช้ทั้งสี รูปทรง และคำ: [ใช้ได้] เขียว / [งดใช้] และ [ต้องสลับกลุ่ม] ส้ม / [ห้ามใช้] แดง ไม่ใช้สีอย่างเดียว ([ห้ามใช้] ใช้กับสารห้ามใช้ตามกฎหมาย และคู่ผสมที่ห้ามผสม)
- **ภาษาบนจอ (คำตัดสิน 11 ธ.ค. 2569 ข้อ 1 แทนกติกา "ภาษาชาวสวน" เดิม)**: ใช้ภาษาแอปมาตรฐาน สุภาพ ตาม docs/mockup/v1-mockup.html
  - คำหลัก: "สาร" "สารกลุ่ม 4" (ไม่ใช่ "กลุ่มยา 4") "ผลิตภัณฑ์" (ไม่ใช่ "ขวด") "งดใช้" (ไม่ใช่ "ต้องเว้น") "ต้องสลับกลุ่ม" (ไม่ใช่ "ต้องคั่น") "รุ่นปัจจุบัน" "สิ้นสุด" "ใช้แล้ว 0/3 ครั้ง" "ใช้ได้อีกครั้งตั้งแต่" "ค่าประมาณ" "บันทึกการสำรวจ" "พบ" (ไม่ใช่ "เจอ")
  - สถานะอากาศ 3 ระดับ: "เหมาะสมต่อการพ่น" / "ควรตรวจสอบอีกครั้ง" / "ไม่แนะนำให้พ่น" (แทน พ่นได้ / ยังไม่แน่ / ควรเลื่อน ของ weather-rules.md หัวข้อ 7 ความหมายและเกณฑ์เดิม เปลี่ยนเฉพาะคำ)
  - เวลาเขียนแบบ 06:00–08:00 น. ไม่ใช้ "6 โมง" "2 ทุ่ม"
  - ชื่อหน้าตาม mockup compact: สวนของฉัน (หน้าหลัก), ปฏิทินงานสวน, วางแผนพ่นสาร, บันทึกการสำรวจ, เพิ่มเติม, บันทึกการพ่นสาร, เลือกผลิตภัณฑ์, (ชื่อผลิตภัณฑ์), ลำดับการผสม, บันทึกสำเร็จ, คำแนะนำกลุ่มสาร, (ชื่อสาร), ผลประเมินสภาพอากาศ, ตรวจสอบก่อนพ่น, ค่าใช้จ่าย, ผลิตภัณฑ์ของฉัน, คลังภาพศัตรูพืช, แจ้งปัญหา, ประวัติการพ่นสาร, การตั้งค่า, ภาพรวมการพ่นสาร, กลุ่มสารคืออะไร, ก่อนเริ่มใช้งาน, ตำแหน่งสวน
  - คำใหม่ (Q21–Q30): "ค่าที่ตั้งเอง" "ไม่มีคำแนะนำระยะห่าง โปรดดูฉลาก" "ใช้เสริมได้ต่อเนื่อง" "อ้างอิงจากชนิดใกล้เคียง" "ไม่มีคำแนะนำสาร" "ตรวจแผลและทาซ้ำ" "สารนี้มีพิษต่อผึ้ง ควรพ่นช่วงเย็นหลังผึ้งกลับรัง" "ใช้ได้อีกกี่ครั้ง" "แผนการพ่นที่เหลือ" "พ่นไปแล้ว"
  - ไม่มีคำว่า "ลุง" บนจอ (ชื่อสวนเริ่มต้นและข้อความใช้ "สวนของฉัน" "ของคุณ")
  - **คำว่า IRAC FRAC PHI ปรากฏเฉพาะใน S9 (ข้อมูลเพิ่มเติมของสาร) S19 (กลุ่มสารคืออะไร) และชื่อแถวในเมนู S21 ที่พาไป S19** ตาม mockup หน้าอื่นใช้ "สารกลุ่ม 4" ข้อความทุกคำอยู่ในไฟล์ ARB ภาษาไทย ไม่ฝังในโค้ด
- **กติกาแบบกระชับ (คำตัดสิน Q12 แบบหลัก compact)**
  - สถานะก่อน รายละเอียดกดดู: สถานะเป็นป้าย 1 บรรทัด (เช่น "งดใช้ถึง 25 ธ.ค.") แตะป้ายแล้วกางคำอธิบายในที่เดิม (ใช้ `ExpansionTile` หรือวิดเจ็ตพับเอง ไม่เปิดหน้าใหม่)
  - ไอคอนแทนประโยค: ฝน ลม นาฬิกา (ชั่วโมงปลอดฝน) ผึ้ง ผสม คู่กับตัวเลขสั้น ยกเว้นคำเตือนแรงเขียนเต็ม (สารห้ามใช้, แถบแดงผึ้งช่วงดอกบาน, ยืนยันคำเตือน S3x)
  - ข้อควรระวังแสดงครั้งแรกครั้งเดียว (S0x) แทนบรรทัดเตือนท้ายทุกหน้าแบบเดิม หน้าที่มีคำแนะนำสารหรืออากาศ (S6 S8 S11 S11b) มีลิงก์เล็ก "ข้อควรระวัง" ท้ายหน้า แตะแล้วกางข้อความ "ข้อมูลในแอปใช้ประกอบการตัดสินใจเท่านั้น โปรดปฏิบัติตามฉลากและคำแนะนำของเจ้าหน้าที่เกษตร · พยากรณ์อาจคลาดเคลื่อนจากสภาพจริง · หากได้ยินเสียงฟ้าร้อง ให้หยุดปฏิบัติงานและเข้าที่กำบังทันที" (คำตามที่ mockup ใช้)
  - คำอธิบายกติกาไม่ซ้ำทุกหน้า: กติกา 3 ครั้งต่อรุ่นอยู่ใน S19 "ทำไมต้องสลับกลุ่ม" หน้าอื่นแสดงผลอย่างเดียว
  - ข้อมูลรองพับไว้: ตารางพยากรณ์รายชั่วโมง ราคา ที่มาของข้อมูล รายการค่าใช้จ่ายรายครั้ง
- ไม่ถามสิ่งที่แอปรู้อยู่แล้ว เติมค่าครั้งก่อนให้เสมอ ลุงพิมพ์ไทยคล่อง จึงให้ค้นชื่อผลิตภัณฑ์ด้วยการพิมพ์ได้ แต่ผลิตภัณฑ์ที่เคยใช้ขึ้นเป็นภาพให้แตะก่อน
- **การนำทาง (Q20)**: แถบล่าง 5 ปุ่ม หน้าหลัก / ปฏิทิน / แผน / สำรวจ / เพิ่มเติม อยู่ในหน้าระดับบนสุด 5 หน้า (S2 S20 S11 S10 S21) หน้าอื่นมีปุ่มย้อนกลับ ปุ่มการตั้งค่า (เฟือง) อยู่มุมบนของหน้าหลัก ปุ่ม "แจ้งปัญหา" ย้ายไปอยู่ในหน้าเพิ่มเติม (S21) ไม่อยู่มุมบนทุกหน้าแล้ว

### 3.2 รายการหน้าจอ

| รหัส | หน้า | ฟีเจอร์ |
|---|---|---|
| S0 | เข้าสู่ระบบ | พื้นฐาน |
| S1 | ตั้งค่าสวน (ชื่อสวน + ระบุตำแหน่งสวน) | พื้นฐาน, 4 |
| S2 | หน้าหลัก | ทุกข้อ |
| S3 | บันทึกการพ่นสาร | 1, 2, 5, 7 |
| S4 | เลือกผลิตภัณฑ์ | 1 |
| S5 | รายละเอียดการใช้ (อัตราต่อถัง ราคา) | 1, 5 |
| S6 | ลำดับการผสมสาร | 7 |
| S7 | บันทึกสำเร็จ | 1, 5 |
| S8 | คำแนะนำกลุ่มสาร | 2 |
| S9 | ข้อมูลเพิ่มเติม (แผ่นล่าง) | 2, 7 |
| S10 | บันทึกการสำรวจ | 3 |
| S11 | วางแผนพ่นสาร: แท็บ "แผนสลับกลุ่มสาร" และ "สภาพอากาศพรุ่งนี้" (ผลประเมิน / ตรวจสอบก่อนพ่น) | 2, 4 |
| S12 | ค่าใช้จ่าย | 5 |
| S13 | ผลิตภัณฑ์ของฉัน | 1, 5 |
| S14 | คลังภาพศัตรูพืช | 6 |
| S15 | แจ้งปัญหา | เพิ่มเติม |
| S16 | ประวัติการพ่นสาร (ซ่อนจากเมนู เข้าจาก S18 "ประวัติทั้งหมด") | 1 |
| S17 | การตั้งค่า | พื้นฐาน |
| S0x | ก่อนเริ่มใช้งาน (ข้อควรระวัง แสดงครั้งแรกครั้งเดียว) | พื้นฐาน |
| S18 | ภาพรวมการพ่นสาร (รวมประวัติ) | 1, 2, 5 |
| S19 | กลุ่มสารคืออะไร + ตารางสาร | 2 |
| S20 | ปฏิทินงานสวน | 2, 3 + บันทึกให้น้ำ/ใส่ปุ๋ย |
| S21 | เพิ่มเติม (เมนู) | ทุกข้อ |

แบบหลักของทุกหน้าคือ mockup compact ภาพจอตัวอักษรด้านล่างของ S0–S17 เขียนก่อน Q12 ให้ดูเนื้อหาและตรรกะ การจัดวาง ความยาวข้อความ และการพับ ให้ยึด mockup หน้าใหม่ S0x S18–S21 และหน้าหลักแบบใหม่อธิบายท้ายหัวข้อนี้

### S0 เข้าสู่ระบบ
```
+--------------------------------------+
|          สมุดพ่นยา สวนทุเรียน         |
|                                      |
|  บันทึกการพ่นสาร แนะนำการสลับกลุ่มสาร   |
|  และตรวจสอบสภาพอากาศก่อนพ่น           |
|                                      |
|  [  เข้าสู่ระบบด้วย Google  ]           |
|                                      |
|  ข้อมูลของคุณจัดเก็บในบัญชีของคุณเท่านั้น |
|  แอปใช้ตำแหน่งสวนเพื่อขอข้อมูล          |
|  พยากรณ์อากาศเท่านั้น                  |
+--------------------------------------+
```
เข้าแล้วครั้งเดียวจำไว้ตลอด ถ้าบัญชีนี้มีสวนแล้ว (เช่น เจ้าของเข้าบัญชีลุง) ไปหน้าหลักเลย

### S1 ตั้งค่าสวน (ครั้งแรก)
```
ตั้งค่าสวน (1/2)  ชื่อสวน
  [ สวนของฉัน               ]      (พิมพ์ได้ หรือใช้ค่านี้)
  [ ถัดไป ]

ตั้งค่าสวน (2/2)  ระบุตำแหน่งสวน
+--------------------------------------+
|  เลื่อนแผนที่ให้หมุดอยู่ตรงกลางสวนของคุณ  |
|  +--------------------------------+  |
|  |          (แผนที่)              |  |
|  |      (หมุดกลางจอ) © OpenStreetMap |  |
|  +--------------------------------+  |
|  [ ค้นหาตำบลหรือหมู่บ้าน         ]     |
|  [ ใช้ตำแหน่งปัจจุบัน (เมื่ออยู่ที่สวน) ] |
|  ใช้ปุ่มนี้เฉพาะเมื่อคุณอยู่ที่สวนเท่านั้น   |
|  หากอยู่ที่บ้าน ตำแหน่งจะคลาดเคลื่อน      |
|  [ ยืนยันตำแหน่ง ]                     |
|  [ ข้ามขั้นตอนนี้ ]                     |
+--------------------------------------+
```
- แผนที่เริ่มที่อำเภอเมืองตราด ไม่ใช้ GPS ตอนเปิดหน้า
- ปุ่ม "ใช้ตำแหน่งปัจจุบัน (เมื่ออยู่ที่สวน)" ขอสิทธิ์ตำแหน่งเฉพาะตอนกด แล้วย้ายหมุดไปที่นั่น ลุงยังต้องกด "ยืนยันตำแหน่ง" อีกครั้ง
- ข้ามได้ ฟีเจอร์อื่นใช้ได้ทุกอย่าง แต่แท็บ "สภาพอากาศพรุ่งนี้" ใน S11 จะพาเข้าหน้านี้ก่อน
- ไม่มีไอคอน emoji ในแอปจริง ใช้ไอคอนหมุด Material

### S2 หน้าหลัก (แบบใหม่ คำตัดสิน Q20 ตาม mockup compact)
```
+--------------------------------------+
| สวนของฉัน  พุธ 9 ธ.ค. 2569        [เฟือง] |
|--------------------------------------|
| พ่นครั้งถัดไป                            |
| 12 ธ.ค.  อีก 3 วัน                      |
| เพลี้ยไฟ 2 · ใบจุด 3                     |
| ▲ ยังไม่มีผลิตภัณฑ์กลุ่ม 2  >             |
|--------------------------------------|
| [ฝน] วันนี้ 30%   |  [ฝน] พรุ่งนี้ 70%    |
|--------------------------------------|
| งานสัปดาห์นี้                  ปฏิทิน >   |
| 10 พฤ. แผนพ่น · รอผลอากาศ  [ตรวจสอบ]     |
| 12 ส.  พ่นสาร · ให้น้ำ                    |
| 15 อ.  ใส่ปุ๋ย                           |
|--------------------------------------|
| ▲ ติดตามผลเพลี้ยไฟ 16 ธ.ค.  >            |
| ▲ ตั้งค่าแบตเตอรี่เพื่อไม่ให้แจ้งเตือนหาย  >   |
| ค่าสารเดือนนี้           1,120 บาท  >     |
| [     + บันทึกการพ่นสาร     ]            |
| หน้าหลัก | ปฏิทิน | แผน | สำรวจ | เพิ่มเติม |
+--------------------------------------+
```
1. **การ์ดพ่นครั้งถัดไป**: วันพ่นที่เร็วที่สุดจากแผน (หัวข้อ 2.9) + ศัตรูพืชและเลขกลุ่มทุกตัวที่มีวันพ่นภายใน 2 วันจากวันนั้น แตะการ์ดไป S11 ถ้าในกลุ่มที่แนะนำไม่มีผลิตภัณฑ์ใน `farm_products` ขึ้นแถว "ยังไม่มีผลิตภัณฑ์สารกลุ่ม N" (แตะไป S13 ผลิตภัณฑ์ของฉัน คำตัดสิน Q33) ถ้าวันพ่นของหลายศัตรูพืชห่างกันไม่เกิน 2 วัน รวมไว้ในการ์ดเดียว (คำตัดสิน Q35 ตัวเลข 2 วันเป็นค่าการแสดงผล ไม่ใช่ค่าวิชาการ) ไม่มีแผนที่มีวันที่: การ์ดขึ้น "ยังไม่มีแผนพ่นสาร" พร้อมปุ่ม "บันทึกการสำรวจ"
2. **อากาศย่อ**: โอกาสฝนสูงสุดในช่วงพ่นประจำ (`default_spray_start`–`end`) ของวันนี้และพรุ่งนี้ จากพยากรณ์ที่ดึงล่าสุด แตะวันนี้ไป S11w แตะพรุ่งนี้ไป S11b ยังไม่ระบุตำแหน่ง: ขึ้น "ระบุตำแหน่งสวนเพื่อดูอากาศ" แตะไป S1 ดึงพยากรณ์ตอนเปิดหน้าหลักได้ไม่เกินชั่วโมงละ 1 ครั้ง
3. **งานสัปดาห์นี้**: 3 รายการแรกจากปฏิทิน (หัวข้อ 2.10) แผนพ่นพรุ่งนี้ที่รอผลขึ้นป้าย "ตรวจสอบ" ตามผลประเมินล่าสุด
4. **เรื่องที่ต้องรู้**: ขึ้นเฉพาะเมื่อมี เรียงตามความสำคัญ: วันติดตามผลที่ถึงแล้วหรือภายใน 7 วัน → แบตเตอรี่ยังไม่ได้ตั้ง → ผลิตภัณฑ์รอระบุสาร → ข้อมูลยังไม่ซิงก์ (Firestore `hasPendingWrites`) แสดงไม่เกิน 3 แถว
5. **ค่าสารเดือนนี้**: บรรทัดเดียว แตะไป S12
6. ปุ่ม "+ บันทึกการพ่นสาร" ปุ่มเดียว เปิด S3 พร้อมเติมสูตรล่าสุด (แทนปุ่ม "ใช้สูตรล่าสุด" แยก นับแตะในหัวข้อ 3.5 จึงเท่าเดิม) แถบล่าง 5 ปุ่ม ปุ่ม 9 ปุ่มของหน้าหลักเดิมย้ายไป S21

### S3 บันทึกการพ่นสาร
```
+--------------------------------------+
| <       บันทึกการพ่นสาร  [แจ้งปัญหา]   |
| วันที่พ่นสาร [ 9 ธ.ค. 2569 v ] พื้นที่: ทั้งสวน |
| ศัตรูพืชเป้าหมาย                        |
| [เพลี้ยไฟ x] [+ เพิ่มเป้าหมาย]           |
|--------------------------------------|
| 1. ทริปโมดา  อัตรา 10 มล. ต่อถัง         |
|    อิมิดาโคลพริด · สารกลุ่ม 4 · ข้อมูลเพิ่มเติม |
|    [งดใช้] ใช้สารกลุ่มนี้ครบ 3 ครั้งใน      |
|    รุ่นปัจจุบันแล้ว งดใช้ถึง 25 ธ.ค.          |
|    ใช้ได้อีกครั้งตั้งแต่ 26 ธ.ค.             |
|    เป็นพิษร้ายแรงต่อผึ้ง ห้ามพ่นในช่วงดอกบาน |
| 2. สารจับใบ ABC  อัตรา 20 มล. ต่อถัง     |
|    สารจับใบ · ไม่นับรวมในการสลับกลุ่มสาร   |
| [ + เพิ่มผลิตภัณฑ์ ]                     |
|--------------------------------------|
| การผสมร่วมกัน: ไม่มีข้อมูลสำหรับคู่นี้       |
|   โปรดตรวจสอบฉลาก หรือทดลองผสมใน       |
|   ภาชนะขนาดเล็กก่อน [ดูลำดับการผสมสาร]   |
|--------------------------------------|
| ขนาดถัง [ 200 ] ลิตร  จำนวนถัง [-] 3 [+] |
| ค่าสาร 85 บาท/ถัง  รวม 255 บาท          |
|   (สารจับใบ ABC ยังไม่ได้ระบุราคา)        |
|--------------------------------------|
| [          บันทึก           ]          |
+--------------------------------------+
```
- "ศัตรูพืชเป้าหมาย" เติมจากการสำรวจที่ยังเปิดอยู่ให้ก่อน ลบได้ ถ้าว่างก็บันทึกได้ (ถือว่าพ่นป้องกัน)
- ถ้ามีคำเตือนสีส้มหรือแดง กด "บันทึก" แล้วขึ้นกล่องยืนยัน 1 ครั้ง: "มีคำเตือน 1 รายการ: สารกลุ่ม 4 ใช้ครบ 3 ครั้งในรุ่นปัจจุบันแล้ว ต้องการบันทึกต่อหรือไม่  [เปลี่ยนผลิตภัณฑ์] [ยืนยันการบันทึก]"
- ผลิตภัณฑ์ที่สถานะ "รอระบุสารออกฤทธิ์" ขึ้นคำเตือนใต้รายการ แตะคำเตือนแล้วไปหน้า "ผลิตภัณฑ์ของฉัน" (S13) ที่รายการนั้น (คำตัดสิน 11 ธ.ค. ข้อ 4)
- ข้อความการผสมมี 3 แบบตามข้อมูล (หัวข้อ 3.3)
- ขนาดถังและจำนวนถังจำค่าครั้งก่อน ครั้งแรกถามขนาดถัง ไม่ตั้งค่าเริ่มต้นเอง

### S4 เลือกผลิตภัณฑ์
```
+--------------------------------------+
| <       เลือกผลิตภัณฑ์   [แจ้งปัญหา]    |
| [ อิมิ|                           ]     |
| ผลิตภัณฑ์ของฉัน (แตะภาพ)                 |
| [ภาพ] ทริปโมดา [ภาพ] ไวต์ออยล์ [ภาพ] ... |
|--------------------------------------|
| ผลการค้นหา "อิมิ"                       |
| ทริปโมดา  อิมิดาโคลพริด 70% WG     >    |
| <ชื่อการค้า>  อิมิดาโคลพริด 10% SL  >    |
| ...                                    |
|--------------------------------------|
| [ ไม่พบในรายการ (ถ่ายภาพฉลาก) ]         |
| [ ปุ๋ยทางใบ / สารจับใบ / อื่นๆ ]          |
+--------------------------------------+
```
- ค้นได้ทั้งชื่อการค้าและชื่อสาร ภาษาไทยและอังกฤษ
- "ไม่พบในรายการ": ถ่ายภาพฉลาก พิมพ์ชื่อผลิตภัณฑ์ เลือกประเภท (สารกำจัดแมลงและไร, สารกำจัดเชื้อรา, ปุ๋ยทางใบ, สารจับใบ, ฮอร์โมน, อื่นๆ) ผลิตภัณฑ์ที่ไม่ทราบสารได้สถานะ "รอระบุสารออกฤทธิ์" บันทึกการพ่นได้ทันที แต่ไม่นับรวมในการสลับกลุ่มสาร จนเจ้าของเติมสารให้ (เจ้าของแก้ในหน้า S13 จากบัญชีเดียวกัน)
- ปุ๋ยทางใบและสารจับใบไม่ต้องทราบสาร ไม่นับรวมในการสลับกลุ่มสาร

### S5 รายละเอียดการใช้
```
+--------------------------------------+
| <       รายละเอียดการใช้  [แจ้งปัญหา]   |
| ทริปโมดา                               |
| อิมิดาโคลพริด 70% WG · สารกลุ่ม 4         |
|                       [ข้อมูลเพิ่มเติม]  |
|--------------------------------------|
| อัตราการใช้ต่อถัง [  10  ] [มล. | กรัม]   |
|            ครั้งล่าสุด: 10 มล.            |
| ราคาต่อหน่วยบรรจุ [  350  ] บาท          |
| ขนาดบรรจุ [ 100 ] [มล. | กรัม]           |
|  ไม่บังคับ สามารถระบุภายหลังได้           |
| [ บันทึก ]                              |
+--------------------------------------+
```
แป้นตัวเลขใหญ่ หน่วยเลือกด้วยปุ่ม ไม่ต้องพิมพ์ ราคาและขนาดถามเฉพาะครั้งแรกของผลิตภัณฑ์นั้น แอปไม่เสนออัตราผสมเอง ถ้ามีอัตราจากคำแนะนำทางการ แสดงในหน้า "ข้อมูลเพิ่มเติม" เท่านั้น หน่วยบนจอใช้ "มล." ตาม mockup (ค่าเดียวกับซีซี) ในข้อมูลเก็บเป็น `ml`

### S6 ลำดับการผสมสาร
ข้อความตาม data/tank_mix_README.md เรียงเฉพาะผลิตภัณฑ์ในถังนี้ตามสูตร (WP/WG ก่อน → SC/SL → EC/ME → สารจับใบสุดท้าย) แสดงเป็นขั้นที่ติ๊กได้
```
ลำดับการผสมสาร
1. อ่านฉลากทุกผลิตภัณฑ์ก่อน หากฉลากระบุลำดับไว้ ให้ปฏิบัติตามฉลาก
2. ใช้น้ำสะอาด ค่า pH ประมาณ 6.5–7
3. ละลายแต่ละผลิตภัณฑ์ในภาชนะขนาดเล็กก่อน แล้วจึงเทรวม
4. เติมน้ำครึ่งถัง แล้วกวนตลอดจนพ่นเสร็จ
5. เติมทริปโมดา (ชนิดผง/เม็ด) รอ 3–5 นาทีให้กระจายตัว
6. เติมสารจับใบ ABC เป็นลำดับสุดท้าย แล้วเติมน้ำจนเต็มถัง
หากไม่เคยผสมคู่นี้ ควรทดลองในภาชนะใสก่อน ตั้งทิ้งไว้ 10–15 นาที
  หากแยกชั้น จับตัวเป็นก้อน เกิดฟอง มีความร้อน หรือตกตะกอน
  ไม่ควรผสมร่วมกัน
                                   [ข้อมูลเพิ่มเติม]
ข้อมูลในแอปใช้ประกอบการตัดสินใจเท่านั้น โปรดปฏิบัติตามฉลากและคำแนะนำของเจ้าหน้าที่เกษตร
```
ถ้ามีชีวภัณฑ์ ฮอร์โมน หรือสารปฏิชีวนะ ขั้นที่ 3 เปลี่ยนเป็น "แยก <ชื่อ> ไปพ่นเดี่ยว ไม่ควรผสมกับสารกำจัดแมลงหรือสารกำจัดเชื้อรา" ผลิตภัณฑ์ที่แอปไม่ทราบสูตร (ผลิตภัณฑ์นอกรายการ) วางไว้หลังผลิตภัณฑ์ที่ทราบ พร้อมข้อความ "ไม่ทราบชนิดสูตร (ผงหรือน้ำ) โปรดตรวจสอบฉลาก"

### S7 บันทึกสำเร็จ
```
+--------------------------------------+
|            บันทึกสำเร็จ                 |
|                ✓                      |
|       บันทึกการพ่นสารเรียบร้อย           |
| 9 ธ.ค. 2569 · ทั้งสวน · 3 ถัง            |
| ทริปโมดา, สารจับใบ ABC                   |
| ค่าใช้จ่ายครั้งนี้ 255 บาท                  |
| ยอดรวมเดือนนี้ 1,120 บาท                 |
|--------------------------------------|
| คำแนะนำครั้งถัดไป: เพลี้ยไฟ               |
|  [งดใช้] สารกลุ่ม 4 ถึง 25 ธ.ค.          |
|  [ใช้ได้] สารกลุ่ม 2                     |
| [ กลับหน้าหลัก ]  [ ดูคำแนะนำทั้งหมด ]   |
+--------------------------------------+
```
(ตัวเลขตัวอย่างประกอบภาพเท่านั้น) ถ้ายังไม่มีสัญญาณ ขึ้นบรรทัด "บันทึกไว้ในเครื่องแล้ว ระบบจะซิงก์ข้อมูลเมื่อเชื่อมต่ออินเทอร์เน็ต" ปุ่ม "ดูคำแนะนำทั้งหมด" ไปหน้าคำแนะนำกลุ่มสาร (S8) พร้อมศัตรูพืชเป้าหมายของการพ่นครั้งนี้ (คำตัดสิน 11 ธ.ค. ข้อ 4)

### S8 คำแนะนำกลุ่มสาร
```
+--------------------------------------+
| <       คำแนะนำกลุ่มสาร  [แจ้งปัญหา]    |
| ศัตรูพืชเป้าหมาย                        |
| [เพลี้ยไฟ x] [ไร x] [+ เพิ่ม]            |
|-- แมลงและไร ---------------------------|
| (การ์ดแบบตัวอย่าง ก และ ข หัวข้อ 2.6-2.7)  |
|-- โรคพืช (เดือนธันวาคม) ----------------|
| โรคที่มีความเสี่ยง:                       |
|  ราแป้ง · ใบจุด · รากเน่าโคนเน่า          |
| [ใช้ได้] สารกลุ่ม 3  ห้ามใช้ติดต่อกัน       |
| [ต้องสลับกลุ่ม] สารกลุ่ม 1  ต้องใช้สาร     |
|   กำจัดเชื้อรากลุ่มอื่นคั่น 1 ครั้งก่อน        |
| [ใช้ได้] สารกลุ่ม M3  ไม่จำกัดจำนวนครั้ง   |
| ...                                    |
|                      [ข้อมูลเพิ่มเติม]   |
| คำแนะนำนี้ครอบคลุมการพ่นครั้งถัดไปเท่านั้น   |
| (แผนหลายรุ่นอยู่ที่ วางแผนพ่นสาร)          |
| ข้อมูลในแอปใช้ประกอบการตัดสินใจเท่านั้น โปรดปฏิบัติตามฉลากและคำแนะนำของเจ้าหน้าที่เกษตร |
+--------------------------------------+
```
- รหัสกลุ่ม FRAC ที่เป็นตัวอักษร (M 03, P 07, BM 02) บนจอเขียนเป็น "สารกลุ่ม M3" "สารกลุ่ม P7" "สารกลุ่ม BM2" ไม่มีคำว่า FRAC
- แตะการ์ดกลุ่มเพื่อดูผลิตภัณฑ์ของฉันและผลิตภัณฑ์ที่มีจำหน่ายในกลุ่มนั้น
- การ์ดแมลงและไรทุกใบมีบรรทัด "รุ่นปัจจุบัน <วันเริ่ม>–<วันสุดท้าย> · วงจรชีวิต W วัน" ก่อนรายการกลุ่ม กลุ่มที่ใช้ครบเพดานขึ้น [งดใช้] พร้อมข้อความ "ใช้ครบ 3 ครั้งในรุ่นก่อนหน้าแล้ว งดใช้ตลอดรุ่นนี้ (<วันเริ่ม>–<วันจบ>) ใช้ได้อีกครั้งตั้งแต่ <วันที่>" (หรือ "...ในรุ่นปัจจุบันแล้ว งดใช้ถึง ..." ถ้ายังอยู่ในรุ่นที่ใช้ครบ) ตามหัวข้อ 2.3 และ 2.6 (เช่น สารกลุ่ม 4 ใช้ได้อีกครั้งตั้งแต่ 26 ธ.ค. 2569)
- กลุ่มที่มีสาร `once_per_generation = 1` (ตอนนี้เฮกซีไทอะซอกซ์ สารกลุ่ม 10) ขึ้น "สารกลุ่ม 10 ใช้ได้ 1 ครั้งต่อรุ่น"
- ถ้าความยาวรุ่นเป็นค่าประมาณ มีป้าย "ค่าประมาณ" เช่น ด้วงกินใบ "วงจรชีวิต 30 วัน (ค่าประมาณ)" เพลี้ยหอยเกล็ดมะพร้าว "วงจรชีวิต 35 วัน (ค่าประมาณ)" (คำตัดสิน 11 ธ.ค. ข้อ 7)
- หน้า "ข้อมูลเพิ่มเติม" ของการ์ดแมลงและไรแสดงข้อความกรมวิชาการเกษตร (2566) "แล้วในช่วงเวลาถัดมาจะต้องหลีกเลี่ยงการใช้สารกลุ่มเดิมซ้ำกันกับสารที่ใช้ในช่วงอายุขัยแรก" เป็นที่มาของการเว้นรุ่น

### S9 ข้อมูลเพิ่มเติม (แผ่นเลื่อนขึ้นจากด้านล่าง)
ที่เดียวที่แสดงรหัสจริงและคำ IRAC FRAC PHI ตัวอย่างสำหรับอิมิดาโคลพริด
```
ข้อมูลเพิ่มเติม
สารออกฤทธิ์          อิมิดาโคลพริด (imidacloprid)
กลุ่มกลไก            IRAC 4 (4A) Neonicotinoids
สถานะการขึ้นทะเบียน   อนุญาตให้ใช้
ความเป็นพิษต่อผึ้ง     สูง (กรมวิชาการเกษตร 2566)
คำแนะนำสำหรับเพลี้ยไฟพริก: 10 มิลลิลิตร/น้ำ 20 ลิตร
PHI                 ไม่มีข้อมูล ให้ดูฉลาก
วงจรชีวิตเพลี้ยไฟ 14 วัน (กรมวิชาการเกษตร 2566)
"แล้วในช่วงเวลาถัดมาจะต้องหลีกเลี่ยงการใช้สารกลุ่มเดิมซ้ำกันกับ
 สารที่ใช้ในช่วงอายุขัยแรก" (กรมวิชาการเกษตร 2566)
สถานะการตรวจ: ยืนยันจากแหล่งที่เปิดอ่าน · ข้อมูลรุ่น ref 2569-12-09
```
เมื่อเปิดจากแท็บแผนสลับกลุ่มสาร แสดงเพิ่ม `reason_th` ที่มา และสถานะการตรวจของ step ที่แนะนำ (หัวข้อ 2.8) PHI แสดงเป็นข้อมูลเท่านั้น ไม่มีการนับถอยหลัง (ไม่อยู่ในรุ่นแรก) ช่อง PHI ว่างแสดงว่า "ไม่มีข้อมูล ให้ดูฉลาก" ไม่แสดงเป็นศูนย์

### S10 บันทึกการสำรวจ
```
+--------------------------------------+
| <       บันทึกการสำรวจ   [แจ้งปัญหา]    |
| [ แมลง ] [ ไร ] [ โรคพืช ]              |
| ศัตรูพืชที่พบ (เลือกจากรายการพร้อมภาพเล็ก)  |
|  เพลี้ยไฟ · เพลี้ยแป้ง · เพลี้ยไก่แจ้ ·      |
|  เพลี้ยหอย · เพลี้ยจักจั่น · หนอนเจาะผล ·   |
|  หนอนกินใบ · ด้วงหนวดยาว · ... ·          |
|  [ไม่ทราบชนิด]       [ดูภาพเปรียบเทียบ]   |
| (ไม่บังคับ) ชนิด: เพลี้ยไฟพริก / ...       |
|--------------------------------------|
| ระยะที่พบ                               |
|        (ไอคอนระยะ ตัวอ่อน)              |
|  ตัวอ่อน                               |
|  ตัวเล็กสีเหลืองอ่อน ไม่มีปีก             |
|  เดินอยู่ใต้ใบอ่อน                       |
|  ไข่ ---- [ตัวอ่อน] ---- ดักแด้ ---- ตัวเต็มวัย |
|  [ ] ไม่ทราบระยะ                        |
|--------------------------------------|
| [ ถ่ายภาพ ] [ เลือกจากอัลบั้ม ]           |
|--------------------------------------|
| เพลี้ยไฟพริก ระยะตัวอ่อน                  |
| พบเมื่อ 9 ธ.ค. 2569                      |
| รุ่นปัจจุบันเริ่มประมาณ 3 ธ.ค.             |
| สิ้นสุด 16 ธ.ค. 2569                     |
| ระบบจะแจ้งเตือนให้ติดตามผลในวันที่ 16 ธ.ค. |
| ในแต่ละรุ่นใช้สารกลุ่มเดียวกันได้ไม่เกิน 3 ครั้ง |
| เมื่อครบแล้วต้องงดใช้กลุ่มนั้นตลอดรุ่นถัดไป  |
| [ ดูคำแนะนำกลุ่มสาร ]  [ บันทึก ]        |
+--------------------------------------+
```
- **เลือกระยะด้วยแถบเลื่อน (คำตัดสิน 11 ธ.ค. ข้อ 6)** แทนปุ่มเลือก
  - จำนวนช่องของแถบ = จำนวนแถวระยะของชนิดนั้นใน pest_life_cycle.csv (ตาราง `pest_stage_offset`) เรียงตามลำดับวงจร เช่น เพลี้ยไฟพริก 4 ช่อง (ไข่ ตัวอ่อน ดักแด้ ตัวเต็มวัย) เพลี้ยไก่แจ้ทุเรียนและเพลี้ยแป้ง 3 ช่อง (ไม่มีดักแด้) ไรแดงแอฟริกัน 3 ช่อง ถ้าเลือกระดับกลุ่ม ใช้ระยะของชนิดที่ให้ค่า W (`window_source_pest_id`)
  - ชนิดที่มีแถวระยะไม่ถึง 2 แถว: ไม่แสดงแถบ ทำแบบ "ไม่ทราบระยะ" (หัวข้อ 2.2)
  - ช่องเริ่มต้นเป็นช่องที่ 2 (ตัวอ่อน/หนอน) เพราะเป็นระยะที่เห็นบ่อย ถ้ามีแค่ 1 ช่องเริ่มที่ช่องนั้น (dev เลือก ปรับได้หลังลุงลองใช้)
  - เลื่อนแล้ว ไอคอน ชื่อระยะ และคำอธิบายสั้นเปลี่ยนทันที วันสิ้นสุดรุ่นคำนวณใหม่ทันทีด้วย `previewObservation` (หัวข้อ 2.2) ไม่ต้องกดปุ่ม
  - ช่องติ๊ก "ไม่ทราบระยะ": แถบจางลง ไอคอนเป็นเครื่องหมายคำถาม คำอธิบาย "ระบบจะนับเต็มรุ่นจากวันที่พบ" และนับเต็มรุ่น
  - ระยะที่ `days_from_gen_start` ว่าง (เช่น ตัวเต็มวัยของเพลี้ยไฟพริก): นับเต็มรุ่นจากวันที่พบ และขึ้นบรรทัด "ไม่มีข้อมูลระยะนี้ จึงนับเต็มรุ่นจากวันที่พบ เพื่อความปลอดภัย"
  - แถบเลื่อนสูงอย่างน้อย 56 dp ช่องห่างกันพอให้นิ้วใส่ถุงมือเลื่อนได้ แตะชื่อระยะใต้แถบเพื่อกระโดดไปช่องนั้นได้ด้วย
- **ไอคอนระยะเป็น asset** (PNG ในแอป ไม่ใช้ package เพิ่ม) ทำตามกลุ่มศัตรูพืช ไม่ใช่รายชนิด: เพลี้ยและเพลี้ยไฟ / หนอนผีเสื้อ / ด้วง / ไร คูณระยะที่กลุ่มนั้นมี (ไข่ ตัวอ่อนหรือหนอน ดักแด้ ตัวเต็มวัย) รวมไม่เกิน 16 ไฟล์ บวกไอคอน "ไม่ทราบระยะ" 1 ไฟล์ คำอธิบายสั้นของแต่ละระยะต้องมาจากข้อมูลจำแนกใน pest_identification.csv (คอลัมน์หน้าตาแต่ละระยะ) ถ้าชนิดใดไม่มี แสดงแค่ชื่อระยะ ไม่แต่งคำอธิบายเอง ไอคอนใน mockup เป็นภาพวาดชั่วคราว
- ตัวอย่างบนจอคือเพลี้ยไฟพริกระยะตัวอ่อน (`days_from_gen_start` = 6): 9 ธ.ค. + (14 − 6) = 17 ธ.ค. เป็นวันแรกของรุ่นถัดไป จอแสดงสิ้นสุด 16 ธ.ค. เลื่อนไปไข่ได้ 22 ธ.ค. ดักแด้ได้ 10 ธ.ค. ตัวเต็มวัยหรือไม่ทราบระยะได้ 22 ธ.ค. พร้อมบรรทัดนับเต็มรุ่น
- ปุ่ม "ดูภาพเปรียบเทียบ" เปิดคลังภาพ (S14) ของกลุ่มนั้น รายการกลุ่มสร้างจากคอลัมน์ `visual_group` ของ pests.csv ไม่พิมพ์ตายตัวในโค้ด
- ถ้าเป็นค่าประมาณ เช่น เพลี้ยจักจั่น หนอนกินใบ หนอนบุ้ง หนอนม้วนใบ ด้วง (30 วัน) เพลี้ยหอยเกล็ดมะพร้าว (35 วัน): "สิ้นสุด ... (ค่าประมาณ)" ใช้แถวค่าประมาณในไฟล์ (คำตัดสินข้อ 9 และ 11 ธ.ค. ข้อ 7) นับกติกากลุ่มสารตามปกติ ไม่มีข้อความว่านับไม่ได้
- แบบ compact (mockup S10): การ์ดผลเหลือ "รุ่นนี้สิ้นสุด <วันที่>" ตัวใหญ่ 1 บรรทัด + บรรทัดเล็ก 1 บรรทัด ("แจ้งเตือนติดตามผลวันที่ ..." หรือ "ไม่มีข้อมูลระยะนี้ นับเต็มรุ่นเพื่อความปลอดภัย") คำอธิบายใต้แถบระยะอ่านจาก `stage_desc_th` (ช่องว่าง = แสดงชื่อระยะอย่างเดียว ไม่แต่งเพิ่ม)
- เลือกรากเน่าโคนเน่า: ขึ้นสวิตช์ "เตือนตรวจแผลและทาซ้ำทุก 7 วัน" (หัวข้อ 2.10) เลือกกลุ่มที่ไม่มีลำดับสาร: หลังบันทึกขึ้นแถว "ไม่มีคำแนะนำสาร" กดขยายเห็นวิธีจัดการโดยไม่ใช้สาร
- วันติดตามผล: แจ้งเตือนในเครื่อง แตะแล้วเปิดหน้าถาม "ยังพบอยู่หรือไม่  [ไม่พบแล้ว] [ลดลง] [เท่าเดิม] [เพิ่มขึ้น]" ถ่ายภาพเพิ่มได้

### S11 วางแผนพ่นสาร (2 แท็บ คำตัดสิน 11 ธ.ค. 2569 ข้อ 5)

หน้าเดียวมี 2 แท็บ: **"แผนสลับกลุ่มสาร"** (แท็บแรก เปิดจากปุ่ม "วางแผนพ่นสาร" ในหน้าหลัก) และ **"สภาพอากาศพรุ่งนี้"** (S11 เดิม เปิดจากการ์ดแผนพ่นสารในหน้าหลักและจากแจ้งเตือน)

**แท็บ 1 แผนสลับกลุ่มสาร** (ตรรกะหัวข้อ 2.8)
```
+--------------------------------------+
| <       วางแผนพ่นสาร     [แจ้งปัญหา]    |
| [แผนสลับกลุ่มสาร] [สภาพอากาศพรุ่งนี้]     |
| อ้างอิงจากศัตรูพืชที่บันทึกการสำรวจไว้       |
| [เพลี้ยไฟ x] [ไรแดง x] [ใบจุด x] [+ เพิ่ม] |
|--------------------------------------|
| แผนสลับกลุ่มสาร 6 สัปดาห์                 |
|  28 พ.ย.     12 ธ.ค.     26 ธ.ค.   8 ม.ค. |
|                  |วันนี้                 |
| เพลี้ยไฟ · รุ่นละ 14 วัน                   |
| [###4 (3/3)###][- - 5 - -][- - 6 - -]   |
|                [//งด 4////]             |
| ไรแดง · รุ่นละ 14 วัน                     |
|      [- - 10 - -][- - 12 - -][- 19 -]   |
| ใบจุด · โรคพืช                           |
|    (M3)          :(3) (M3) (11)         |
| [ทึบ] พ่นแล้ว [ประ] แผนแนะนำ [ลาย] งดใช้   |
| (จุด) จุดพ่น (โรค)                        |
| แถบแต่ละช่วงคือ 1 รุ่นของศัตรูพืช           |
| แตะแถบเพื่อดูรายละเอียด                    |
|--------------------------------------|
| เพลี้ยไฟ                                 |
|  รุ่นที่ 1 · 28 พ.ย.–11 ธ.ค. [พ่นแล้ว] กลุ่ม 4 (3/3) |
|  รุ่นที่ 2 · 12–25 ธ.ค. [แนะนำ] กลุ่ม 5   |
|    [งดใช้] สารกลุ่ม 4 ตลอดรุ่นที่ 2         |
|  รุ่นที่ 3 · 26 ธ.ค.–8 ม.ค. [แนะนำ] กลุ่ม 6 |
|  ผลิตภัณฑ์ของฉันในกลุ่ม 5: ยังไม่มี          |
|    · ดูผลิตภัณฑ์ที่มีจำหน่าย                |
| ไรแดง                                   |
|  รุ่นปัจจุบัน · 3–16 ธ.ค. [แนะนำ] กลุ่ม 10  |
|    สารกลุ่ม 10 ใช้ได้ 1 ครั้งต่อรุ่น          |
|  รุ่นถัดไป · 17–30 ธ.ค. [แนะนำ] กลุ่ม 12   |
| ใบจุด (โรคพืช)                           |
|  1 ธ.ค. [พ่นแล้ว] กลุ่ม M3                |
|  ครั้งถัดไป [แนะนำ] กลุ่ม 3                |
|    สารกลุ่ม 3 ห้ามใช้ติดต่อกัน              |
|    ต้องสลับกับกลุ่มอื่นทุกครั้ง               |
|                      [ข้อมูลเพิ่มเติม]   |
| ข้อมูลในแอปใช้ประกอบการตัดสินใจเท่านั้น      |
| โปรดปฏิบัติตามฉลากและคำแนะนำของเจ้าหน้าที่เกษตร |
| [ วางแผนพ่นพรุ่งนี้ ]                     |
+--------------------------------------+
```
(เลขกลุ่มและวันที่ในภาพเป็นตัวอย่างจาก mockup ยังไม่ผ่าน durian-expert ของจริงอ่านจาก rotation_sequences.csv)

- **เลือกศัตรูพืช**: ชิปเติมจากการสำรวจที่สถานะ `open` ทุกรายการ ลบได้ "+ เพิ่ม" เลือกศัตรูพืชอื่นจากรายการเดียวกับ S10 ถ้าไม่มีการสำรวจที่เปิดอยู่ ขึ้น "ยังไม่มีการสำรวจที่ต้องติดตาม" พร้อมปุ่ม "บันทึกการสำรวจ" และ "+ เพิ่ม"
- **กราฟเส้นเวลา 6 สัปดาห์** (42 วัน): เริ่มที่วันเริ่มรุ่นปัจจุบันที่เก่าที่สุดของศัตรูพืชที่เลือก แต่ไม่ก่อนวันนี้ − 28 วัน แถวละศัตรูพืช ชื่อและ "รุ่นละ W วัน" (หรือ "โรคพืช") อยู่บรรทัดเหนือแถบ เพื่อให้แถบกว้างเต็มจอ
  - แมลงและไร: แบ่งช่วงตามรุ่น (เส้นคั่นบางระหว่างรุ่น) เลนบนเป็นแถบการใช้ เลนล่างเป็นแถบงดใช้
  - **แถบทึบ = พ่นแล้ว** (รุ่นที่ผ่านมาหรือรุ่นปัจจุบันที่มีการพ่น เลขกลุ่มที่ใช้มากที่สุดและ "(ใช้/เพดาน)") **แถบเส้นประ = กลุ่มที่แนะนำ** **แถบลาย = งดใช้** (ช่วงงดใช้จริงและช่วงที่งดตามข้อสมมติของแผน)
  - **เลขกลุ่มเขียนในแถบเสมอ** ตัวหนาไม่เล็กกว่า 18 sp ถ้าแถบแคบจนใส่ "(3/3)" ไม่ได้ เหลือแค่เลขกลุ่ม ห้ามตัดเลขกลุ่ม
  - โรคพืช: จุดรายครั้ง จุดทึบ = พ่นแล้ว (วางตามวันที่จริง) จุดเส้นประ = ครั้งถัดไปที่แนะนำ วางเรียงหลังเส้น "วันนี้" ระยะเท่ากัน ไม่มีวันที่ (หัวข้อ 2.8)
  - เส้นแนวตั้ง "วันนี้" ข้ามทุกแถว
  - สถานะใช้รูปแบบเส้น (ทึบ ประ ลาย จุด) คู่กับสี ไม่ใช้สีอย่างเดียว มีคำอธิบายสัญลักษณ์ใต้กราฟ
  - แตะแถบหรือจุดแล้วเลื่อนลงไปที่บรรทัดเดียวกันในการ์ดด้านล่าง
  - วาดด้วย `CustomPainter` ของ Flutter ไม่เพิ่ม package กราฟ
- **การ์ดรายการแผนแยกตามศัตรูพืช** ใต้กราฟ ทำหน้าที่เป็นตารางแทนกราฟ ข้อมูลครบเท่ากราฟ (คนที่อ่านกราฟไม่ถนัดอ่านการ์ดอย่างเดียวได้) แต่ละรุ่น: ช่วงวันที่ สถานะ [พ่นแล้ว] / [แนะนำ] เลขกลุ่ม กลุ่มที่งดใช้ในรุ่นนั้น และ "ผลิตภัณฑ์ของฉันในกลุ่ม N" หรือ "ยังไม่มี · ดูผลิตภัณฑ์ที่มีจำหน่าย" ข้อความพิเศษ: กลุ่มเดียว ไม่มีกลุ่มที่ใช้ได้ งดใช้สำหรับศัตรูพืชอีกตัว ค่าประมาณ (หัวข้อ 2.8)
- ปุ่ม "วางแผนพ่นพรุ่งนี้" สลับไปแท็บ "สภาพอากาศพรุ่งนี้"
- แผนล่วงหน้า 3 รุ่น ทางถอยถ้าไม่ทันกำหนดคือ 2 รุ่น (หัวข้อ 5) จอไม่เปลี่ยนนอกจากจำนวนแถบ
- **แบบ compact (mockup S11)**: หัวกราฟ "6 สัปดาห์ข้างหน้า" การ์ดรายการพับเหลือ 1 บรรทัดต่อศัตรูพืช เช่น "เพลี้ยไฟ งดกลุ่ม 4 ถัดไป กลุ่ม 2" กดกางเห็นรายรุ่น ("รุ่นที่ 1 (28 พ.ย.–11 ธ.ค.) กลุ่ม 4 ครบ 3/3 · รุ่นที่ 2 ...") วันพ่นในแผน ระยะห่างพร้อมป้าย "ตามเอกสาร" / "ค่าที่ตั้งเอง" และปุ่มตั้ง "ปกติพ่นทุกกี่วัน" ป้าย "อ้างอิงจากชนิดใกล้เคียง" และ "ผลิตภัณฑ์ของฉันในกลุ่ม N: ยังไม่มี" ข้อความคำแนะนำที่อธิบายกติกาซ้ำถูกถอดออก ท้ายแท็บมีลิงก์ "ข้อควรระวัง" ปุ่ม "วางแผนพ่นพรุ่งนี้" ลอยเหนือแถบล่าง
- แถวพิเศษ: กลุ่มที่ไม่มีลำดับสาร "ไม่มีคำแนะนำสาร" (กางเห็นวิธีไม่ใช้สาร ไม่มีแถบ) / รากเน่าโคนเน่า "ตรวจแผลและทาซ้ำ ดูในปฏิทิน" (ไม่มีแถบ) / แถวเสริมจุลินทรีย์ "ใช้เสริมได้ต่อเนื่อง"

**แท็บ 2 สภาพอากาศพรุ่งนี้** (S11 เดิม คำตามคำตัดสิน 11 ธ.ค. ข้อ 1)
```
S11a ตั้งแผน
+--------------------------------------+
| <       วางแผนพ่นสาร     [แจ้งปัญหา]    |
| [แผนสลับกลุ่มสาร] [สภาพอากาศพรุ่งนี้]     |
| พุธ 10 ธ.ค. 2569                        |
| ช่วงเวลาที่จะพ่น [06:00] ถึง [10:00]      |
| ระบบจะแจ้งผลการประเมินสภาพอากาศ          |
| เวลาประมาณ 20:00 น.                     |
| ผลเบื้องต้น (พยากรณ์รอบ 07:00 น.)         |
|   [ควรตรวจสอบอีกครั้ง] ลมค่อนข้างสงบ      |
|   รอพยากรณ์รอบถัดไป                     |
| [ บันทึกแผนพ่นพรุ่งนี้ ]                  |
+--------------------------------------+

การแจ้งเตือนหลังดึงพยากรณ์ 19:45 น. (หรือ 20:15 น. ถ้ารอบใหม่ยังไม่ออก) ความหมายตาม weather-rules.md หัวข้อ 7 คำตาม mockup
  "เหมาะสมต่อการพ่นสารพรุ่งนี้ (06:00–10:00 น.) ฝนน้อย ลมอ่อน"
  "ไม่แนะนำให้พ่นสารพรุ่งนี้ (06:00–10:00 น.) คาดว่าจะมีฝนช่วง 06:00–08:00 น."
  "ควรตรวจสอบอีกครั้งก่อนพ่นสารพรุ่งนี้ (06:00–10:00 น.) โปรดตรวจสอบสภาพอากาศในเช้าวันพ่น"

S11b ผลประเมินสภาพอากาศ
+--------------------------------------+
| <    ผลประเมินสภาพอากาศ  [แจ้งปัญหา]    |
| [ไม่แนะนำให้พ่น]                         |
| คาดว่าจะมีฝนช่วง 06:00–08:00 น.          |
| หลังพ่น: คาดว่าฝนจะเริ่มประมาณ 14:00 น.   |
| สูตรที่เลือกต้องการช่วงปลอดฝนประมาณ       |
|   24 ชั่วโมง หากฉลากระบุต่างจากนี้         |
|   ให้ปฏิบัติตามฉลาก                      |
| พยากรณ์รายชั่วโมง (ตาราง)                 |
| พยากรณ์รอบ 13:00 น. อัปเดตเมื่อ 19:46 น.  |
| พยากรณ์อากาศอาจคลาดเคลื่อนจากสภาพจริง     |
|   ในพื้นที่ หากได้ยินเสียงฟ้าร้อง ให้หยุด     |
|   ปฏิบัติงานและเข้าที่กำบังทันที โปรดตรวจสอบ |
|   สภาพอากาศจริงอีกครั้งก่อนผสมสาร         |
| ข้อมูลในแอปใช้ประกอบการตัดสินใจเท่านั้น      |
| โปรดปฏิบัติตามฉลากและคำแนะนำของเจ้าหน้าที่เกษตร |
| [ เปลี่ยนวันพ่น ] [ ยกเลิกแผน ]           |
+--------------------------------------+

S11c ตรวจสอบก่อนพ่น (เปิดจากแจ้งเตือนตอนเช้าเวลาเริ่มพ่นที่ตั้งไว้ หรือจากการ์ดหน้าหลัก)
  ดึงพยากรณ์ล่าสุดอีกรอบ เช่น "[เหมาะสมต่อการพ่น] พยากรณ์ล่าสุด 05:50 น. ฝนน้อย ลมอ่อน" แล้วให้ติ๊ก
  [ ] ไม่มีเมฆฝนก่อตัวและไม่มีเสียงฟ้าร้อง
  [ ] ลมอ่อน ใบไม้ไหวเล็กน้อย ฝุ่นไม่ฟุ้ง กิ่งเล็กไม่เคลื่อนไหว
  [ ] ใบพืชไม่เปียกชุ่มจนมีน้ำหยด
  [ ] อ่านฉลากผลิตภัณฑ์เรียบร้อยแล้ว
  [ ดูเรดาร์ตรวจอากาศ ] (เปิดเรดาร์ของกรมอุตุนิยมวิทยาในเบราว์เซอร์ บอกว่าเวลาบนภาพต้องบวก 7 ชม.)
  [ เริ่มพ่นและบันทึก ]  [ เลื่อนการพ่น ]
```
- เกณฑ์ทั้งหมดตาม docs/weather-rules.md ของ fon รายละเอียดการคำนวณในหัวข้อ 3.4 ของเอกสารนี้ ตัวเลขบนจอ S11b เป็นตัวอย่างประกอบภาพเท่านั้น คำ 3 ระดับบนจอ: เหมาะสมต่อการพ่น = พ่นได้ (GO) / ควรตรวจสอบอีกครั้ง = ยังไม่แน่ (UNSURE) / ไม่แนะนำให้พ่น = ควรเลื่อน (POSTPONE)
- ชั่วโมงปลอดฝน (เช่น "ประมาณ 24 ชั่วโมง") มาจาก `rainfast_hours` ของสารที่จะพ่น หรือ `rainfree_hours_default` = 6 ชม. เมื่อสารยังไม่มีค่า (หัวข้อ 3.4)
- ข้อติ๊กเรื่องลมใน S11c ใช้คำบอกลมหน้างานตาม weather-rules.md หัวข้อ 6.2 ข้อติ๊กเรื่องฟ้าร้องและเมฆเป็นตัวกันฟ้าคะนองหลัก เพราะพยากรณ์ไม่มีข้อมูลฟ้าคะนองที่ใช้ได้ (หัวข้อ 3.4)
- คำตอบของลุงตอนเช้า (พ่นแล้ว / เลื่อน / ฝนตกหลังพ่น) เก็บไว้ใน `spray_plans.actual_result` สำหรับวัดความแม่นที่สวนจริงตามที่ fon ขอ

### S12 ค่าใช้จ่าย
```
+--------------------------------------+
| <       ค่าใช้จ่าย        [แจ้งปัญหา]    |
| [< พ.ย.]      ธ.ค. 2569       [ม.ค. >]  |
| ค่าสารรวมเดือนนี้  1,120 บาท              |
| พ่นสาร 4 ครั้ง                           |
| มี 2 ผลิตภัณฑ์ที่ยังไม่ได้ระบุราคา [ระบุราคา] |
|--------------------------------------|
| รายการพ่นสาร                            |
| 9 ธ.ค. · 3 ถัง            255 บาท      |
| 7 ธ.ค. · 4 ถัง            340 บาท      |
| ...                                    |
|--------------------------------------|
| แยกตามผลิตภัณฑ์                          |
| ทริปโมดา                  620 บาท      |
| ไวต์ออยล์                  300 บาท      |
+--------------------------------------+
```
สูตร: ราคาต่อหน่วย = ราคาต่อหน่วยบรรจุ ÷ ขนาดบรรจุ (แปลงเป็น มล. หรือ กรัม: 1 ลิตร = 1000 มล., 1 กก. = 1000 กรัม) ค่าสารต่อถัง = ผลรวมของ (อัตราการใช้ต่อถัง × ราคาต่อหน่วย) ค่าสารต่อครั้ง = ค่าต่อถัง × จำนวนถัง รวมเดือน = ผลรวมต่อครั้งของเดือนนั้น ใช้ราคาที่บันทึกไว้ตอนพ่น ถ้าเปลี่ยนราคาภายหลัง ครั้งเก่าไม่เปลี่ยน ถ้าลุงใส่ราคาให้ผลิตภัณฑ์ที่เคยใช้แต่ยังไม่มีราคา แอปถาม "ต้องการใช้ราคานี้กับรายการก่อนหน้าด้วยหรือไม่" ถ้าหน่วยบรรจุกับหน่วยที่ใช้ต่อถังต่างกัน (มล. กับ กรัม) แอปไม่แปลงเอง ขึ้น "หน่วยไม่ตรงกัน ไม่สามารถคำนวณค่าใช้จ่ายได้"

### S13 ผลิตภัณฑ์ของฉัน
รายการผลิตภัณฑ์ที่เคยใช้ พร้อมภาพ ชื่อ สาร สารกลุ่ม ราคา ขนาดบรรจุ สถานะ ("รอระบุสารออกฤทธิ์" เด่นชัด) แตะเพื่อแก้ราคา ถ่ายภาพผลิตภัณฑ์ หรือ (เจ้าของ) เลือกสารให้ผลิตภัณฑ์นอกรายการ ทางเข้า 4 ทาง (คำตัดสิน 11 ธ.ค. ข้อ 4 และ Q33): ปุ่ม "ระบุราคา" ใน S12 / แตะคำเตือน "รอระบุสารออกฤทธิ์" ใน S3 (เปิดที่รายการนั้น) / แถว "ผลิตภัณฑ์ของฉัน" ใน S17 / ป้าย "ยังไม่มีผลิตภัณฑ์สารกลุ่ม N" บนการ์ดพ่นครั้งถัดไปของ S2 (เปิดรายการปกติ ด้านบนมีบรรทัด "ยังไม่มีผลิตภัณฑ์สารกลุ่ม N" และปุ่ม "+ เพิ่มผลิตภัณฑ์")

### S14 คลังภาพศัตรูพืช
```
[ แมลง ] [ ไร ] [ โรค ]
เพลี้ยไฟ  (4 ภาพ)
  [ภาพใหญ่ ปัดซ้าย-ขวา]  ที่มาภาพ: ...
  ลักษณะแต่ละระยะ               >
  ตำแหน่งที่พบ                   >
  ช่วงที่มักพบ                    >
  ลักษณะความเสียหาย              >
  ชนิดที่คล้ายกันและวิธีแยก         >
  วิธีสำรวจในสวน                 >
  [ บันทึกการพบศัตรูพืชนี้ ]
```
- เนื้อหาจาก pest_identification.csv (19 ชนิด) และ pest_images.csv (77 รูป ครอบคลุม 19 ชนิดเดียวกัน) ชนิดที่ไม่มีภาพหรือไม่มีวิธีจำแนกแสดง "ยังไม่มีภาพ" ไม่ซ่อนชื่อ
- แสดงที่มาทุกภาพ รูป 76 จาก 77 รูปมีสถานะ "ยังไม่ได้ขออนุญาต" คำตัดสินข้อ 10: ใช้ในต้นแบบที่ส่งให้ลุงคนเดียวได้ ก่อนขายต้องขออนุญาตเจ้าของรูปหรือถ่ายรูปเองแทน (หัวข้อ 7.1)

### S15 แจ้งปัญหา
```
| <       แจ้งปัญหา                      |
| รายละเอียดปัญหาหรือข้อเสนอแนะ             |
| [ พิมพ์รายละเอียด...                  ] |
| [ แนบภาพ ] [ แนบภาพหน้าจอ ]             |
| เมื่อกดส่ง ระบบจะเปิดหน้าแชร์               |
| โปรดเลือก LINE และแชทของผู้ดูแล            |
| [ ส่งข้อความ ]                           |

หลังกลับเข้าแอปจาก LINE
| ✓ ส่งข้อความเรียบร้อย                      |
|   ขอบคุณสำหรับข้อเสนอแนะ                  |
| [ กลับหน้าหลัก ]                         |
```
กด "ส่งข้อความ" แล้วแอป (1) บันทึกลง `feedback` ในบัญชี และ (2) เปิดหน้าแชร์ของเครื่องพร้อมข้อความและรูป ให้ลุงเลือก LINE แล้วเลือกแชทของเจ้าของ เจ้าของจึงรู้ทันทีผ่าน LINE ไม่ต้องมีระบบแจ้งเตือนข้ามเครื่องที่ต้องตั้งเซิร์ฟเวอร์ ข้อความแนบรุ่นแอปและชื่อหน้าที่กด เมื่อหน้าแชร์ปิดและกลับเข้าแอป ขึ้นหน้า "ส่งข้อความเรียบร้อย" (คำตัดสิน 11 ธ.ค. ข้อ 4) แอปรู้แค่ว่าหน้าแชร์ปิดแล้ว ไม่รู้ว่าข้อความถึง LINE จริง (`share_plus` บน Android ไม่ยืนยันผลการส่ง) ข้อความจึงขึ้นทุกครั้งที่กลับมา และรายการยังอยู่ใน `feedback` เสมอ ถ้าลุงกดยกเลิกในหน้าแชร์ ข้อความก็ยังขึ้น ข้อนี้ยอมรับได้ในต้นแบบ

### S16 ประวัติการพ่นสาร
รายการเรียงวันล่าสุดก่อน แต่ละรายการมีวันที่ ผลิตภัณฑ์ และ "เป้าหมาย: <ศัตรูพืช>" แตะเพื่อดู แก้ หรือลบ (ลบ = ซ่อน กู้คืนได้ใน 30 วันจากปุ่ม "รายการที่ถูกลบ") แก้ย้อนหลังแล้วการคำนวณกลุ่มสารคำนวณใหม่ทันที **ตามแบบ compact S16 ไม่อยู่ในเมนู** ส่วน "พ่นไปแล้ว" ของ S18 แสดงรายการล่าสุด และลิงก์ "ประวัติทั้งหมด" เปิดหน้านี้ (ใช้วิดเจ็ตแถวเดียวกับ S18)

### S17 การตั้งค่า
เปิดจากเฟืองมุมบนของหน้าหลัก และจาก S21 แบ่งหมวดตาม mockup compact ค่าปัจจุบันแสดงในแถว
- **สวน**: ตำแหน่งสวน (S1) · ผลิตภัณฑ์ของฉัน (S13) · ขนาดถังเริ่มต้น · ช่วงเวลาพ่นประจำ · **ช่วงดอกบาน** (คำตัดสิน Q34 ผู้ใช้ตั้งเอง ใช้กับแถบแดงผึ้ง หัวข้อ 2.5 เลือกวันเริ่ม–วันจบ เพิ่มได้หลายช่วง ยังไม่มีใน mockup) · **ระยะห่างการพ่นที่ตั้งเอง** (ใหม่ คำตัดสิน Q21 รายการศัตรูพืชที่มีลำดับสาร แต่ละแถวแสดง "ตามเอกสาร 7 วัน" หรือ "ค่าที่ตั้งเอง 10 วัน" หรือ "ไม่มีคำแนะนำระยะห่าง" แตะเพื่อตั้งด้วยปุ่ม − / + หรือ "ใช้ค่าตามเอกสาร" ทางเข้าเดียวกันมีในแถวที่กางแล้วของ S11) โรคที่ไม่มีระยะห่างจากเอกสาร (คำตัดสิน Q42): ยังให้ผู้ใช้ตั้งเอง และแสดงค่าจากพืชอื่นเป็นคำแนะนำใต้ช่อง เช่น "พืชอื่นใช้ 7–10 วัน (ยังไม่มีข้อมูลในทุเรียน)" ค่านี้แสดงอย่างเดียว ไม่ใช้คำนวณจนกว่าผู้ใช้กดตั้ง ตัวเลขอ่านจากไฟล์ของ durian-expert **คอลัมน์ `hint_interval_text_th` (ที่มา `hint_source_ids`) ใน spray_intervals.csv** ถ้าว่าง ไม่แสดงบรรทัดนี้
- **แจ้งเตือน**: แจ้งเตือนสภาพอากาศ เปิด/ปิด · แบตเตอรี่ (ป้าย "ควรตั้งค่า" ถ้ายังไม่ได้ตั้ง)
- **ข้อมูล**: ส่งออกข้อมูล (CSV) · เวอร์ชันข้อมูลอ้างอิง
- ออกจากระบบ

### S0x ก่อนเริ่มใช้งาน (ใหม่ แสดงครั้งแรกครั้งเดียว)
หลังเข้าสู่ระบบครั้งแรกของบัญชีนี้ (ยังไม่มี `farms.caution_ack_at`) ก่อน S1 หัวข้อ "ข้อควรทราบ" 3 ข้อตาม mockup: ข้อมูลในแอปใช้ประกอบการตัดสินใจ ฉลากและคำแนะนำของเจ้าหน้าที่เกษตรมาก่อนเสมอ / พยากรณ์อากาศอาจคลาดเคลื่อนจากสภาพจริงที่สวน / หากได้ยินเสียงฟ้าร้อง ให้หยุดปฏิบัติงานและเข้าที่กำบังทันที บรรทัดเล็ก "ข้อความนี้แสดงครั้งเดียว ดูซ้ำได้จากลิงก์ 'ข้อควรระวัง' ในแต่ละหน้า" ปุ่ม "รับทราบ" บันทึก `caution_ack_at` แล้วไป S1 ขั้นทั่วไปของการผสม (อ่านฉลาก น้ำสะอาด ละลายแยก) ที่ย้ายออกจาก S6 ตาม mockup ให้รวมไว้ในหน้านี้เป็นข้อที่ 4 (dev เสนอ ข้อความต้องยืนยันกับเจ้าของ เพราะ mockup S0x ยังไม่มี)

### S18 ภาพรวมการพ่นสาร (ใหม่ คำตัดสิน Q18)
รวม 3 เรื่องในหน้าเดียว เข้าจาก S21 (แทน "ประวัติการพ่นสาร" เดิม)
1. **ตัวเลข 3 ช่อง**: พ่นแล้วเดือนนี้ (ครั้ง) · แผนที่เหลือ (จำนวนวันพ่นในแผนตั้งแต่วันนี้) · ครั้งถัดไป (วันที่)
2. **ผลิตภัณฑ์ของฉัน: ใช้ได้อีกกี่ครั้ง** ตาราง ผลิตภัณฑ์ · กลุ่ม · รุ่นนี้ · ใช้ได้อีก เฉพาะผลิตภัณฑ์ที่ `counts_for_rotation` และรู้กลุ่ม
   - แมลงและไร: "รุ่นนี้" = ใช้แล้ว/เพดาน ของกลุ่มนั้น จาก `insectGroupStatus` ของศัตรูพืชที่เปิดอยู่ (ถ้าหลายตัว ใช้ตัวที่เหลือน้อยที่สุด) "ใช้ได้อีก" = เพดาน − ใช้แล้ว หรือ "0 ถึง <วันจบงดใช้>" ถ้างดใช้ ถ้าสารมี `max_per_year` ใช้ค่าที่น้อยกว่า
   - โรค: "รุ่นนี้" แสดงเป็น "ใช้แล้ว n/เพดาน ต่อปี" จาก `diseaseGroupStatus` และ "ใช้ได้อีก" = min(เพดานต่อปี − ใช้แล้ว, ถ้าเพดานพ่นติดกันถึงแล้ว = 0 "ต้องสลับกลุ่ม")
   - บรรทัดเล็กใต้ตาราง: "แมลงและไรนับต่อรุ่น (ไม่เกิน 3 ครั้ง) · โรคพืชนับต่อ 365 วันและการพ่นติดกัน"
   - ไม่มีศัตรูพืชที่เปิดอยู่: ใช้ W ต่ำสุดของประเภทตามหัวข้อ 2.3 ข้อ "ไม่มีศัตรูที่เปิดอยู่"
3. **แผนการพ่นที่เหลือ**: วันพ่นในแผนทุกศัตรูพืชจาก `planDates()` เรียงวัน แถวละวัน "12 ธ.ค. เพลี้ยไฟ · 2 + ใบจุด · 3" บรรทัดเล็กเหตุผล 1 บรรทัด (เช่น "เริ่มรุ่นที่ 2 ของเพลี้ยไฟ งดกลุ่ม 4" "กลุ่ม 4 กลับมาใช้ได้" "บังคับเปลี่ยนกลุ่ม ใช้กลุ่มเดิมครบ 3 ครั้งในรุ่นนี้") ศัตรูพืชที่ไม่มีระยะห่างไม่อยู่ในรายการนี้
4. **พ่นไปแล้ว**: 4 รายการล่าสุด วันที่ ผลิตภัณฑ์ + ป้ายกลุ่ม เป้าหมาย ถัง บาท ลิงก์ "ประวัติทั้งหมด" (S16) และ "กลุ่มสารคืออะไร" (S19)

### S19 กลุ่มสารคืออะไร (ใหม่ คำตัดสิน Q18)
หน้าเดียวที่อธิบายคำว่า IRAC และ FRAC ตรง ๆ (ร่วมกับ S9) เข้าจาก S21, S8 "ทำไมต้องสลับกลุ่ม", S9, S18 (ป้าย "ยังไม่มีผลิตภัณฑ์สารกลุ่ม N" บน S2 ไป S13 แทน คำตัดสิน Q33)
- หัวข้อพับ 4 ข้อ ข้อความตาม mockup: ทำไมต้องสลับกลุ่มสาร · IRAC สารกำจัดแมลงและไร (รวมกติกากรมฯ 3 ครั้งต่อรุ่นแล้วงดตลอดรุ่นถัดไป) · FRAC สารกำจัดเชื้อรา (กลุ่ม M เสี่ยงดื้อต่ำ เพดานพ่นติดกันและต่อปีต่างกัน) · ดูเลขกลุ่มจากฉลากอย่างไร ข้อความเหล่านี้อธิบายกติกาที่มีแหล่งอยู่แล้วในเอกสารนี้ ไม่มีตัวเลขใหม่ ต้องให้เจ้าของอ่านยืนยันก่อนใส่ ARB
- **ตารางสาร**: ทุกแถวของ `active_ingredient` (ตอนนี้ 43 สาร) คอลัมน์ สาร (ชื่อไทย + กลุ่มทางเคมี + สถานะทะเบียนถ้าไม่ใช่ "ใช้ได้" + "(1 ครั้ง/รุ่น)" ถ้า `once_per_generation = 1`) · กลุ่ม (`moa_group_code` + ระบบ) · ผึ้ง ("สูง" ถ้า `bee_toxicity = high` และ `bee_verified = 1`, "สูง*" ถ้ายังไม่ยืนยัน, "–" ถ้าว่าง) ชิปกรอง ทั้งหมด / แมลงและไร / โรคพืช และช่องค้นชื่อสาร เรียงตามระบบแล้วเลขกลุ่ม แตะแถวเปิด S9 ของสารนั้น
- ข้อมูลอ่านจาก reference.json ทั้งหมด หน้านี้ไม่มีการคำนวณ

### S20 ปฏิทินงานสวน (ใหม่ คำตัดสิน Q18 Q19)
ตามตรรกะหัวข้อ 2.10 หน้าตาตาม mockup: หัวเดือน ‹ › · ชิปกรอง พ่นสาร / ใส่ปุ๋ย / ให้น้ำ (สีต่างกัน) · ตารางเดือน วันละจุดตามงาน (จุดทึบ = ทำแล้ว จุดกลวง = แผน ใช้รูปทรงคู่สี) · คำอธิบายสัญลักษณ์ · รายการของวันที่เลือก แถวละงาน "ชื่องาน · ประเภท · แผน/ทำแล้ว · รายละเอียดสั้น" แถวแผนพ่นมีลิงก์ "ดูแผน" (S11) แถวตรวจแผลมีปุ่มตามหัวข้อ 2.10 · ปุ่มล่าง "+ ให้น้ำ / ใส่ปุ๋ย" และ "+ พ่นสาร" (S3) วาดตารางเดือนด้วย `GridView` ธรรมดา ไม่เพิ่ม package ปฏิทิน

### S21 เพิ่มเติม (ใหม่ คำตัดสิน Q20)
เมนู 8 แถวตาม mockup: ภาพรวมการพ่นสาร (S18) · ค่าใช้จ่าย (S12) · ผลิตภัณฑ์ของฉัน (S13) · คำแนะนำกลุ่มสาร (S8) · กลุ่มสาร (IRAC / FRAC) (S19) · คลังภาพศัตรูพืช (S14) · การตั้งค่า (S17) · แจ้งปัญหา (S15) แถวละ 56 dp ขึ้นไป

### 3.3 ตรรกะการเตือนผสมยา (ฟีเจอร์ 7)

```
function mixMessages(items):
    pairs = all unordered pairs of items (เฉพาะขวดที่รู้สาร)
    for (x, y) in pairs:
        rows = tank_mix_warning where match(row.item_a, x) and match(row.item_b, y)
                                   or match(row.item_a, y) and match(row.item_b, x)
        if rows: show each row.farmer_message with level by problem_type:
             ห้ามผสม / ใบไหม้ / ตกตะกอน / เชื้อดื้อยา        -> [ห้ามผสม] แดง
             รอคำรับรองผู้ผลิต                           -> [ห้ามผสม จนกว่าฉลากระบุว่าผสมได้] แดง
             ผสมได้แต่ต้องระวัง / ยาเสื่อม                -> [ควรระวัง] ส้ม
        else: show "การผสมร่วมกัน: ไม่มีข้อมูลสำหรับคู่นี้ โปรดตรวจสอบฉลาก หรือทดลองผสมในภาชนะขนาดเล็กก่อน"
    for each item: show CONDITION_* rows ของสารนั้น (เช่น ไวต์ออยล์ + อากาศร้อนจัด) เป็นข้อควรระวัง
    if 2+ fungicides same FRAC group: show SAME_FUNGICIDE_GROUP message
    if item.kind in (biological, hormone, antibiotic) and other pesticide present: show แถวของประเภทนั้น
    always link "ดูลำดับการผสมสาร" (S6)

match(cell, item): cell เป็นรายการ id สาร -> ตรงเมื่อ item.ai_ids มี id ใดใน cell
                    cell เป็นรหัสประเภท    -> ตรงตามตารางในหัวข้อ 1.2
```
คู่ที่อยู่ในตารางแต่ฉลากบอกต่าง ให้ทำตามฉลาก ข้อความนี้อยู่ท้ายทุกคำเตือน เพราะ tank_mix_README.md บอกว่ายังไม่มีเอกสารที่ทดสอบในทุเรียน

### 3.4 ตรรกะ "พรุ่งนี้เช้าพ่นได้ไหม" (ฟีเจอร์ 4)

เกณฑ์ทั้งหมดของฟีเจอร์ 4 อยู่ใน **docs/weather-rules.md** ของ fon: ช่วงเวลาที่ตรวจ (หัวข้อ 3.1) กฎ P1-P5 / U1-U6 ตามลำดับ (หัวข้อ 3.2) อายุพยากรณ์ (หัวข้อ 5) คำบนจอ (หัวข้อ 7) และค่า key ของตาราง `weather_rule` (หัวข้อ 8) สคริปต์ `build_reference.py` คัดค่าจากหัวข้อ 8 เข้า `weather_rule` พร้อมสถานะและแหล่ง **เอกสารนี้และโค้ดไม่ใส่ตัวเลขเกณฑ์อากาศเอง** ทุกค่าอ้างด้วยชื่อ key

```
function decide(plan, fc):            # fc = พยากรณ์รายชั่วโมงของ Open-Meteo (ecmwf_ifs) ที่พิกัดสวน
    if farm.location_confirmed_at == null: return NEED_LOCATION
    s = plan.window_start; e = plan.window_end           # ของวัน plan_date
    R = rainFreeHours(plan)                              # ดูข้างล่าง

    # ชุดป้ายเวลา ตาม weather-rules.md 3.1
    # ฝนและโอกาสฝนของ Open-Meteo เป็นค่าของ "ชั่วโมงก่อนหน้า" (ป้าย 07:00 = ฝน 06:00-07:00)
    SPRAY_RAIN = labels in (s, e]          # precipitation, precipitation_probability ช่วงพ่น
    AFTER_RAIN = labels in (e, e + R]      # precipitation, precipitation_probability ช่วงปลอดฝน
    INSTANT    = labels in [s, e]          # wind_speed_10m, Delta T (ค่า ณ เวลานั้น)
    GUST       = labels in (s, e]          # wind_gusts_10m (ค่าสูงสุด 3 ชม.ก่อนหน้า)

    reasons = []
    for rule in [P1..P5, U1..U6] ตามลำดับใน weather-rules.md 3.2:
        if rule.status == "รอค่า": skip
        if rule ตรงในชุดป้ายของมัน: reasons.append(rule.id, rule.level, ข้อความหัวข้อ 7, ป้ายเวลาที่ตรง)
    verdict = POSTPONE "ไม่แนะนำให้พ่น" ถ้ามีข้อ P / UNSURE "ควรตรวจสอบอีกครั้ง" ถ้ามีข้อ U / GO "เหมาะสมต่อการพ่น"
    always: บรรทัดคงที่ "พยากรณ์อากาศอาจคลาดเคลื่อนจากสภาพจริงในพื้นที่" + "พยากรณ์รอบ HH:MM น. อัปเดตเมื่อ HH:MM น."
            เวลาที่ฝนเริ่มหลังช่วงปลอดฝน และคำเตือนฝนหนักช่วง (e+R, e+24] ตาม key rain_tail_warn_mm (ไม่เปลี่ยนระดับ)

function rainFreeHours(plan):
    items = ขวดในแผน หรือขวดของ "ใช้สูตรล่าสุด" ถ้ายังไม่เลือก
    hs = [max(ai.rainfast_hours for ai in item.ai_ids if มีค่า) for item in items ที่นับกลุ่มยา]
    hs = แทนขวดที่ไม่มีค่าด้วย weather_rule.rainfree_hours_default      # = 6 ชม. (คำตัดสิน 11 ธ.ค. ข้อ 2)
    return max(hs) หรือ weather_rule.rainfree_hours_default ถ้าไม่มีขวด
    # สารกำจัดแมลงและไรมี rainfast_hours = 24 ในไฟล์ จึงได้ 24 ชม. ตามข้อมูล ค่า 6 ชม. ใช้กับสารกำจัดเชื้อราที่ไม่มีค่า

function deltaTRule():                 # U5 แก้ตามคำตัดสิน 11 ธ.ค. 2569 ข้อ 2 (delta_t_mode = "high_only")
    if Delta T > delta_t_max ที่ป้ายใดใน INSTANT: → UNSURE "ควรตรวจสอบอีกครั้ง"
    Delta T < delta_t_min: ไม่นับ ไม่เปลี่ยนระดับ และไม่ขึ้นข้อความ
    # ต่างจาก U5 ใน weather-rules.md ที่นับทั้งต่ำและสูง แอปใช้ค่าในตาราง weather_rule ไม่แก้ไฟล์ของ fon
```
- **ป้ายเวลา (แก้จากร่างก่อน)**: ร่างเดิมใช้ชั่วโมงใน [s, e) ซึ่งนับผิด เพราะนับป้าย s ที่เป็นฝนก่อนเริ่มพ่น และตกป้าย e ที่เป็นฝนชั่วโมงสุดท้ายของช่วงพ่น ตอนนี้ฝนช่วงพ่นใช้ (s, e] ฝนช่วงปลอดฝนใช้ (e, e+R] ตาม weather-rules.md หัวข้อ 2 ข้อ 1 และ 3.1 ช่วงปลอดฝนนับจาก e (เวลาจบที่ตั้ง) ไม่ใช่เวลาที่พ่นเสร็จจริง
- **ฟ้าคะนอง: แอปไม่พึ่งกฎ P1** รหัส 95-99 จาก ecmwf_ifs แทบไม่มี (weather-rules.md หัวข้อ 2 ข้อ 4) โค้ดยังตรวจ P1 ไว้ แต่ไม่นับว่าเป็นตัวกันฟ้าคะนอง ความปลอดภัยเรื่องนี้อยู่ที่ข้อติ๊ก "ไม่มีเมฆฝนก่อตัวและไม่มีเสียงฟ้าร้อง" ใน S11c ปุ่มเรดาร์ โอกาสฝน และบรรทัด "หากได้ยินเสียงฟ้าร้อง ให้หยุดปฏิบัติงานและเข้าที่กำบังทันที" ที่แสดงทุกผล unit test ไม่ใช้กรณีฟ้าคะนองเป็นตัววัดว่าเลื่อนได้
- **ตัดสินแล้ว 11 ธ.ค. 2569 (ข้อ 2)**: (1) `rainfree_hours_default` = 6 ชม. ใช้กับสารกำจัดเชื้อราที่ไม่มี `rainfast_hours` สารกำจัดแมลงและไรใช้ 24 ชม. ตามข้อมูลในไฟล์ (2) `delta_t_mode` = `high_only`: Delta T ต่ำกว่า 2 ไม่นับ ขึ้น "ควรตรวจสอบอีกครั้ง" เฉพาะ Delta T เกิน 8 ผลคือเช้าชื้นที่ตราด (ตัวอย่าง 1b ของ weather-rules.md) ได้ "เหมาะสมต่อการพ่น" ทั้งสองค่ายังเก็บในตาราง `weather_rule` แก้ได้โดยไม่แก้โค้ด
- ข้อสังเกตที่เจ้าของควรรู้: `rainfast_hours` ของยาฆ่าแมลงและไรในไฟล์ตอนนี้เป็น 24 ชม. ทุกตัว ช่วงปลอดฝน (e, e+R] จึงยาวถึง 24 ชม. เมื่อมีขวดยาฆ่าแมลง ฤดูฝนอาจได้ "ไม่แนะนำให้พ่น" หรือ "ควรตรวจสอบอีกครั้ง" บ่อย (weather-rules.md 4.3 ประเมินไว้แบบเดียวกัน) แอปทำตามค่าในไฟล์ ไม่ลดเอง ถ้าเห็นว่าเลื่อนบ่อยเกินจริง ต้องให้ durian-expert ทบทวนค่าในไฟล์
- บนจอบอกชั่วโมงปลอดฝนที่ใช้เสมอ เช่น "สูตรที่เลือกต้องการช่วงปลอดฝนประมาณ 24 ชั่วโมง หากฉลากระบุต่างจากนี้ ให้ปฏิบัติตามฉลาก"
- ประกาศเตือนภัยของกรมอุตุฯ ต้องลงทะเบียนขอคีย์ ไม่อยู่ในแผนหลัก ทำเมื่อมีเวลาเหลือ (หัวข้อ 5 ช่วง 4) ถ้าต่อได้ ให้เป็น "ไม่แนะนำให้พ่น" ทันทีตาม weather-rules.md 3.2
- คำขอ Open-Meteo: `https://api.open-meteo.com/v1/forecast?latitude=..&longitude=..&models=ecmwf_ifs&hourly=temperature_2m,relative_humidity_2m,precipitation,precipitation_probability,weather_code,wind_speed_10m,wind_gusts_10m&wind_speed_unit=kmh&timezone=Asia/Bangkok&forecast_days=3` พิกัดปัดเหลือ 2 ตำแหน่งทศนิยม (ราว 1 กม. เล็กกว่าช่องตาราง 9 กม.) ไม่ส่งข้อมูลอื่น และอ่านเวลารอบจากไฟล์สถานะของแบบจำลอง

**เวลาดึงพยากรณ์ตอนเย็น (ตาม `evening_fetch_time` ใน weather-rules.md หัวข้อ 8)**: รอบ 13:00 น. ของ Open-Meteo พร้อมให้ดึงราว 19:09-19:39 น. ตอนกด "บันทึกแผนพ่นพรุ่งนี้" แอปตั้งงานเบื้องหลังให้ทำงาน 19:45 น. (ต้องมีอินเทอร์เน็ต) อ่านเวลารอบจากไฟล์สถานะ (meta.json) ก่อน
- ถ้าได้รอบ 13:00 น. แล้ว: ดึงพยากรณ์ ตัดสิน แจ้งเตือนทันที
- ถ้ายังเป็นรอบ 07:00 น.: ตั้งงานลองใหม่ 20:15 น. ครั้งนั้นใช้รอบที่มี และบอกเวลารอบบนจอ
- แจ้งเตือนสำรอง 20:30 น. "เปิดแอปเพื่อดูผลประเมินสภาพอากาศพรุ่งนี้" ยกเลิกเมื่องานเบื้องหลังทำสำเร็จ เหตุผล: Android และ Samsung เลื่อนงานเบื้องหลังได้ การมีสำรองทำให้ลุงได้แจ้งเตือนอย่างน้อยหนึ่งอัน
- เวลา 19:45 / 20:15 / 20:30 เก็บเป็นค่าตั้ง ไม่ฝังในโค้ด เก็บ `forecast_run_at` (จาก meta.json) และ `fetched_at` ลงทุกแผน

### 3.5 ขั้นตอนการกด: เปิดแอปจนบันทึกการพ่นเสร็จ

นับเฉพาะการแตะหลังแอปเปิดที่หน้าหลักแล้ว (เปิดแอปจากหน้าจอโทรศัพท์อีก 1 ครั้ง) เป้าหมายต้องนับซ้ำบนเครื่องจริง

**กรณีที่พบบ่อย: ใช้สูตรล่าสุด จำนวนถังเท่าเดิม**
| ลำดับ | ลุงทำอะไร | แตะ |
|---|---|---|
| 1 | หน้าหลัก แตะ "ใช้สูตรล่าสุด (7 ธ.ค.: ...)" | 1 |
| 2 | หน้า S3 เติมผลิตภัณฑ์ อัตราต่อถัง ขนาดถัง จำนวนถัง วันนี้ และ "ศัตรูพืชเป้าหมาย" จากการสำรวจที่ยังเปิดอยู่ ลุงอ่านคำเตือน แตะ "บันทึก" | 1 |
| 3 | ถ้ามีคำเตือนสีส้มหรือแดง แตะ "ยืนยันการบันทึก" (หรือ "เปลี่ยนผลิตภัณฑ์") | 0-1 |
| 4 | หน้า S7 แตะ "กลับหน้าหลัก" | 1 |
| รวม | | 3-4 |

**กรณีสูตรใหม่ 2 ผลิตภัณฑ์ (ที่เคยใช้ 1 รายการ รายการใหม่ที่มีในรายชื่อ 1 รายการ)**
| ลำดับ | ลุงทำอะไร | แตะ |
|---|---|---|
| 1 | "บันทึกการพ่นสาร" | 1 |
| 2 | "+ เพิ่มผลิตภัณฑ์" → แตะภาพผลิตภัณฑ์ที่เคยใช้ (อัตราต่อถังเติมจากครั้งก่อน) | 2 |
| 3 | "+ เพิ่มผลิตภัณฑ์" → แตะช่องค้น พิมพ์ชื่อ 3-5 ตัวอักษร → แตะผลการค้นหา | 3 + พิมพ์ |
| 4 | หน้า S5 พิมพ์อัตราต่อถัง เลือกหน่วย (ราคาข้ามได้) → "บันทึก" | 2 + ตัวเลข |
| 5 | อ่านข้อความการผสม (และแตะ "ดูลำดับการผสมสาร" ถ้าต้องการ) | 0-1 |
| 6 | ครั้งแรกเท่านั้น: ใส่ขนาดถัง | 0-2 |
| 7 | ปรับจำนวนถัง +/- | 0-3 |
| 8 | "บันทึก" → (ยืนยันคำเตือนถ้ามี) → "กลับหน้าหลัก" | 2-3 |
| รวม | | ประมาณ 10-17 ครั้ง และพิมพ์ชื่อ 1 ครั้ง |

**ลำดับในชีวิตจริงที่แอปรองรับ**: หัวค่ำ "วางแผนพ่นสาร" → แท็บ "สภาพอากาศพรุ่งนี้" → "บันทึกแผนพ่นพรุ่งนี้" (S11a, 3 แตะ ถ้าเปิดจากการ์ดแผนพ่นสารในหน้าหลักเหลือ 2 แตะ) → ราว 19:45-20:15 แจ้งเตือน → เช้า แจ้งเตือนเปิด S11c → ติ๊กตรวจสอบ → "เริ่มพ่นและบันทึก" เปิด S3 พร้อมสูตรครั้งก่อน → ระหว่างผสม ดู S6 ลำดับการผสมสาร → พ่นเสร็จแตะ "บันทึก"

---

## 4. Package หลักของ Flutter และค่าใช้จ่าย

ตรวจเวอร์ชันบน pub.dev และนโยบายผู้ให้บริการเมื่อ 9 ธ.ค. 2569 เฉพาะรายการที่ระบุเลข รายการอื่นให้ตรวจเวอร์ชันล่าสุดบน pub.dev ตอนสร้างโปรเจกต์ และใช้ Flutter stable รุ่นล่าสุด

| งาน | Package | เหตุผล | ค่าใช้จ่าย |
|---|---|---|---|
| เชื่อม Firebase | `firebase_core` | จำเป็นสำหรับทุกบริการ Firebase | 0 |
| เข้าด้วย Google | `firebase_auth` (ใช้ `signInWithProvider(GoogleAuthProvider())` บน Android) และ `google_sign_in` ถ้าทางแรกมีปัญหา | วิธีแรกไม่ต้องตั้งค่า Credential Manager เพิ่ม ลดจุดพังในต้นแบบ | 0 (Authentication บนแพ็กเกจ Spark) |
| ข้อมูลผู้ใช้ + เก็บในเครื่อง + ซิงก์ | `cloud_firestore` 7.2.0 | มีที่เก็บในเครื่องและคิวส่งขึ้นในตัว ไม่ต้องเขียนระบบซิงก์ | 0 ภายในโควตาฟรี: เก็บ 1 GiB อ่าน 50,000 / เขียน 20,000 / ลบ 20,000 ครั้งต่อวัน ส่งออก 10 GiB ต่อเดือน เอกสารละไม่เกิน 1 MiB (firebase.google.com/docs/firestore/quotas) |
| รูป | `image_picker` (ย่อรูปด้วยพารามิเตอร์ `maxWidth`/`imageQuality` ในตัว) | ถ่ายรูปหรือเลือกจากเครื่องได้ทันที ไม่ต้องเพิ่ม package ย่อรูป | 0 รูปเก็บใน Firestore แบบ base64 ไม่ใช้ Cloud Storage for Firebase เพราะตั้งแต่ 3 ก.พ. 2026 ต้องใช้แพ็กเกจ Blaze (ต้องผูกบัตร) ทั้งโปรเจกต์ใหม่และเก่า (firebase.google.com/docs/storage/faqs-storage-changes-announced-sept-2024) |
| แผนที่ปักหมุด | `flutter_map` 8.4.0 + `latlong2` กับแผ่นแผนที่ OpenStreetMap | ไม่ต้องมีคีย์ ไม่ต้องผูกบัตร | 0 ต้องทำตามนโยบาย OSM: ใช้ URL `https://tile.openstreetmap.org/{z}/{x}/{y}.png` ตั้ง User-Agent ระบุชื่อแอป แสดงเครดิต OpenStreetMap บนแผนที่ ห้ามโหลดเก็บไว้ใช้ออฟไลน์ (operations.osmfoundation.org/policies/tiles) ใช้แค่ตอนปักหมุดจึงเบามาก |
| ค้นชื่อสถานที่บนแผนที่ | Open-Meteo Geocoding API ผ่าน `http` | ฟรี ไม่มีคีย์ ส่งเฉพาะคำค้น | 0 |
| ตำแหน่งตอนอยู่ที่สวน | `geolocator` | ใช้ครั้งเดียวเมื่อกด "ฉันอยู่ที่สวนตอนนี้" ขอสิทธิ์เฉพาะตอนนั้น | 0 |
| พยากรณ์ | `http` เรียก Open-Meteo | เบาที่สุด | 0 สำหรับใช้แบบไม่ใช่การค้า ไม่เกิน 10,000 ครั้งต่อวัน ต้องให้เครดิต CC-BY 4.0 (open-meteo.com/en/terms) **ถ้าขายแอป ต้องใช้แผนเสียเงินของ Open-Meteo หรือตั้งเซิร์ฟเวอร์เอง** |
| งานเบื้องหลังตอนหัวค่ำ | `workmanager` 0.10.10 | ตั้งงานครั้งเดียวให้ทำงานหลังเวลาที่กำหนดเมื่อมีอินเทอร์เน็ต | 0 |
| แจ้งเตือนตามเวลา | `flutter_local_notifications` 23.0.4 + `timezone` | แจ้งเตือนสำรอง 20:30 แจ้งวันดูผลศัตรูพืช แจ้งตอนเช้า ใช้โหมดไม่ตรงเวลาเป๊ะ (inexact) จึงไม่ต้องขอสิทธิ์ exact alarm ที่ Android 14 ปิดไว้เป็นค่าเริ่มต้น | 0 |
| ส่ง "แจ้งปัญหา" ทาง LINE | `share_plus` | ใช้หน้าแชร์ของเครื่อง ไม่ต้องใช้ LINE API หน้า "ส่งข้อความเรียบร้อย" ขึ้นเมื่อแอปกลับมาทำงาน (`AppLifecycleState.resumed`) หลังเปิดหน้าแชร์ | 0 |
| เปิดหน้าเรดาร์และหน้าตั้งค่าแบตเตอรี่ | `url_launcher` | | 0 |
| ค่าตั้งค่าเล็ก ๆ | `shared_preferences` | | 0 |
| ภาษาไทยและวันที่ พ.ศ. | `flutter_localizations`, `intl` (ปี + 543 เอง) | ข้อความทั้งหมดอยู่ในไฟล์ ARB ภาษาไทย | 0 |
| ข้อมูลอ้างอิง | ไม่ใช้ package อ่าน `assets/reference.json` ด้วย `dart:convert` | ข้อมูลอ้างอิงมีไม่กี่ร้อยแถว โหลดเข้าหน่วยความจำได้สบาย ไม่ต้องมีฐานข้อมูลในเครื่องอีกตัว | 0 |
| กราฟเส้นเวลาแผนสลับกลุ่มสาร (S11) | ไม่ใช้ package ใช้ `CustomPainter` ของ Flutter | กราฟมีแค่แถบ จุด เส้นวันนี้ และลายเส้น package กราฟทั่วไปไม่มีแถบลาย/เส้นประแบบนี้ตรง ๆ และเพิ่มขนาดแอป | 0 |
| ไอคอนระยะศัตรูพืช (S10) | ไม่ใช้ package ไฟล์ PNG ใน assets | ไม่ต้องเพิ่มตัวอ่าน SVG | 0 |
| จัดการสถานะหน้าจอ | ไม่ใช้ package เพิ่ม ใช้ `StreamBuilder` กับ stream ของ Firestore และคลาสบริการธรรมดา | แอป 22 หน้า (รวม S0x S18–S21) คนเขียนคนเดียว ลดสิ่งที่ต้องเรียน | 0 |
| ปฏิทินเดือน (S20) และแถบล่าง | ไม่ใช้ package ใช้ `GridView` และ `NavigationBar` ของ Material 3 | ตารางเดือนมีแค่วันที่กับจุด ไม่ต้องลาก/สลับมุมมอง | 0 |

**รวมค่าใช้จ่ายรายเดือน: 0 บาท** ไม่ต้องผูกบัตรกับ Firebase (อยู่บน Spark) ไม่ต้องมีคีย์แผนที่ ค่าใช้จ่ายที่อาจเกิดในอนาคตเมื่อขาย: Open-Meteo แบบการค้า, ผู้ให้บริการแผนที่ที่รองรับการค้า, และถ้าต้องการเก็บรูปเต็มขนาดต้องย้ายไป Cloud Storage บน Blaze

**ทางเลือกที่ไม่ใช้และเหตุผล**
- ฐานข้อมูลในเครื่องแยก (`drift` หรือ `sqflite`) + เขียนซิงก์เอง: ควบคุมได้มากกว่า แต่ใช้เวลาเพิ่ม 1-2 สัปดาห์ ไม่ทันวันที่ 9 ม.ค. ถ้าจะเปลี่ยนภายหลัง โครงสร้างในหัวข้อ 1.3 ย้ายไปเป็นตารางได้ตรง ๆ
- Google Maps ภาพดาวเทียม: ลุงจำสวนจากภาพดาวเทียมได้ง่ายกว่า แต่ต้องมีคีย์และบัญชีเรียกเก็บเงิน เจ้าของตัดสินแล้วให้ใช้ OpenStreetMap กับปุ่ม "ฉันอยู่ที่สวนตอนนี้" (หัวข้อ 7.1)
- Firebase Cloud Messaging สำหรับแจ้งเตือน: ต้องมีเซิร์ฟเวอร์ส่ง (Cloud Functions ต้องใช้ Blaze) จึงใช้แจ้งเตือนในเครื่องแทน

**การส่ง APK ทาง LINE (ต้องเตรียมตั้งแต่ช่วงแรก)**
- สร้าง keystore สำหรับเซ็นแอป 1 ชุด เก็บสำรองไว้นอกเครื่อง (ไม่ใส่ในโค้ดหรือ git) และลงทะเบียนลายนิ้วมือ SHA-1 และ SHA-256 ของ keystore นี้ใน Firebase ไม่อย่างนั้นปุ่มเข้าด้วย Google จะใช้ไม่ได้บนเครื่องลุง ถ้าทำ keystore หาย ลุงต้องลบแอปแล้วลงใหม่ (ข้อมูลไม่หายเพราะอยู่ใน Firebase)
- ส่ง APK แบบ release ไม่ใช่ debug ลุงต้องอนุญาต "ติดตั้งแอปที่ไม่รู้จัก" ให้ LINE หนึ่งครั้ง และอาจเจอคำเตือนของ Play Protect ให้แตะติดตั้งต่อ ควรมีคนอยู่ด้วยตอนติดตั้งครั้งแรก
- Samsung ปิดงานเบื้องหลังของแอปที่ไม่ได้มาจาก Play Store บ่อย ตอนติดตั้งต้องตั้ง แบตเตอรี่ของแอป = "ไม่จำกัด" (หน้า S17 มีปุ่มพาไป)

---

## 5. แผนทำงานแยกช่วง (ช่วงละ 1 ฟีเจอร์ ทดสอบได้ก่อนเริ่มช่วงถัดไป)

**เจ้าของเลือกทางเลือก ค แล้ว (คำตัดสิน Q31, 11 ธ.ค. 2569): แบ่งส่ง 2 รอบ** แต่ละช่วงจบด้วยสิ่งที่เจ้าของรันใน Android Studio ได้ และรายการตรวจ ถ้าช่วงไหนไม่ผ่าน ไม่เริ่มช่วงถัดไป ตรรกะคำนวณทุกตัวมี unit test รันด้วย `flutter test` จำนวนวันมาจากการประเมินใหม่ในหัวข้อ 8.1 (คลาดเคลื่อนราว ±3 วัน)

**รอบ 1 ส่ง 9 ม.ค. 2570 "วงจรก่อนพ่น"** (12 ธ.ค. 2569–8 ม.ค. 2570 งาน 27.5 วัน + สำรอง 1 วัน)
| ลำดับ | ช่วง | วันที่ | ขอบเขตในรอบนี้ |
|---|---|---|---|
| 1 | 0 ฐาน | 12–15 ธ.ค. (3.5 วัน) | ตามแถว "0 ฐาน" ในตารางรายละเอียดด้านล่าง + โครงแถบล่าง 5 ปุ่ม + S21 + S0x + สคริปต์อ่าน spray_intervals และแยก `;` `+` `role` |
| 2 | 1 บันทึกการพ่นสาร | 15–20 ธ.ค. (5.5 วัน) | ตามแถว "1" + ป้ายสถานะแบบพับ, `method`, ช่วงดอกบานใน S17 (Q34) + แถบแดงผึ้ง, S16 ใช้แถวร่วมกับ S18 |
| 3 | 2 คำแนะนำกลุ่มสาร | 21–27 ธ.ค. (7 วัน) | ตามแถว "2" + เพดาน 365 วันรายสาร, จุลินทรีย์ไม่นับ, 8 กลุ่มไม่มีสาร, ป้ายชนิดใกล้เคียง |
| 4 | 2ข แผนสลับกลุ่มสาร | 28–31 ธ.ค. (4 วัน) | แผน **2 รุ่น** (`HORIZON_GENERATIONS = 2`) มีวันพ่น (`intervalFor` `perGeneration` `planDates` ข้อสมมติ Q32) ยังไม่มีจอตั้งระยะห่างเอง |
| 5 | 4 สภาพอากาศพรุ่งนี้ | 1–5 ม.ค. (5 วัน) | ตามแถว "4" ทดสอบบน Samsung จริง 3 คืนให้จบก่อนส่ง |
| 6 | S18 + หน้าหลักแบบใหม่ | 6–7 ม.ค. (2 วัน) | การ์ดพ่นครั้งถัดไป (รวมวันที่ห่างกัน ≤ 2 วัน Q35, ป้ายไป S13 Q33), อากาศย่อ, เรื่องที่ต้องรู้, S18 **ยังไม่มี**งานสัปดาห์นี้และค่าสารเดือนนี้ |
| 7 | ปิดรอบ 1 | 8 ม.ค. (0.5 วัน + สำรอง 1 วัน) | APK release รอบ 1 ติดตั้งทับบนเครื่องจริงแล้วข้อมูลเดิมยังอยู่ ส่ง 9 ม.ค. |

ถ้าช่วง 2 หรือ 2ข ช้า ย้าย S18 + หน้าหลักแบบใหม่ไปรอบ 2 (หน้าหลักรอบ 1 ใช้แบบย่อของช่วง 1)

**รอบ 2 ส่ง 25 ม.ค. 2570 ส่วนที่เหลือ** (10–25 ม.ค. งานราว 13.5 วัน + สำรอง 2 วัน)
| ลำดับ | ช่วง | วันที่ | ขอบเขต |
|---|---|---|---|
| 1 | 3 บันทึกการสำรวจ S10 | 10–12 ม.ค. | ตามแถว "3" |
| 2 | S20 ปฏิทิน + งานสัปดาห์นี้บนหน้าหลัก + ตรวจแผล | 13–15 ม.ค. | หัวข้อ 2.10 |
| 3 | แผน 3 รุ่น + ค่าที่ตั้งเอง | 15–16 ม.ค. | `HORIZON_GENERATIONS = 3`, `pest_settings` + จอตั้งใน S17/S11 พร้อมคำแนะนำค่าจากพืชอื่น (Q42 คอลัมน์ `hint_interval_text_th`) |
| 4 | S19 กลุ่มสาร + ตารางสาร | 17 ม.ค. | |
| 5 | 5 ค่าใช้จ่าย (+ ค่าสารเดือนนี้บนหน้าหลัก) | 18 ม.ค. | ตามแถว "5" |
| 6 | 6 คลังภาพ | 19 ม.ค. | ตามแถว "6" |
| 7 | 7 การผสมสาร | 20–21 ม.ค. | ตามแถว "7" |
| 8 | 8 ปิดงาน | 22–23 ม.ค. | ตามแถว "8" |
| 9 | สำรอง | 24–25 ม.ค. | ส่ง 25 ม.ค. |

**ข้อควรรู้ 11 ธ.ค. 2569**: เครื่องที่ dev ใช้ยังไม่มี Flutter, Android SDK และ JDK ช่วง 0 เริ่มเขียนโค้ดแอปได้เมื่อเจ้าของติดตั้งเครื่องมือและทำขั้นตอนใน docs/setup-firebase-steps.md ถ้าเริ่มหลัง 12 ธ.ค. วันที่ทั้งตารางเลื่อนตามและวันสำรองรอบ 1 (1 วัน) จะหมด

ตารางรายละเอียดด้านล่างใช้ดูขอบเขตและวิธีทดสอบของแต่ละช่วง **คอลัมน์วันที่เป็นแผนเดิมก่อน Q31 ไม่ใช้แล้ว** ให้ใช้วันที่ในตารางรอบ 1 / รอบ 2 ข้างบน

| ช่วง | วันที่เดิม (ไม่ใช้แล้ว) | สร้างอะไร | เจ้าของทดสอบอย่างไร |
|---|---|---|---|
| 0 ฐาน | 10-12 ธ.ค. | โปรเจกต์ Flutter, โปรเจกต์ Firebase (Spark), เข้าด้วย Google, กฎความปลอดภัย, สร้างสวน (ชื่อ ยังไม่มีแผนที่), สคริปต์ `tool/build_reference.py` สร้าง reference.json, keystore และ APK release ฉบับแรก | รันบนเครื่องจำลองและ Samsung จริง: เข้าด้วย Google ได้ ออกแล้วเข้าใหม่เห็นสวนเดิม เข้าด้วยบัญชีอื่นไม่เห็นสวนนี้ ส่ง APK ทาง LINE ให้ตัวเองแล้วติดตั้งได้ รันสคริปต์แล้วได้จำนวนแถวตรงกับ data/README.md ข้อตรวจคอลัมน์ใหม่ในหัวข้อ 1.2 ผ่าน (ช่องว่างของ `days_from_gen_start` ออกมาเป็น null ไม่ใช่ 0, `once_per_generation = 1` คือ hexythiazox และ propargite, `bee_toxicity` มีแค่ high/moderate/low/ว่าง และจำนวนแต่ละระดับตรงกับไฟล์, ราแป้งมี 2 แถวแยกตามสาร, `hint_interval_text_th` อยู่เฉพาะแถว user_setting) unit test ของสคริปต์: `python -m unittest discover -s app/tool -v` |
| 1 บันทึกการพ่นสาร (ฟีเจอร์ 1) | 13-17 ธ.ค. (ลด 1 วัน) | S2 แบบย่อ (มีปุ่มการตั้งค่า), S3, S4, S5 (ไม่มีราคา), S7, S13, S16, S17 แบบย่อ, คำเตือนทะเบียนหมด/ห้ามใช้ และผึ้ง, ผลิตภัณฑ์นอกรายการ + ทางจากคำเตือน "รอระบุสารออกฤทธิ์" ไป S13, ปุ๋ยทางใบและสารจับใบ, "ใช้สูตรล่าสุด", "แจ้งปัญหา" (S15) พร้อมหน้า "ส่งข้อความเรียบร้อย" ข้อความทุกคำตาม mockup ใส่ใน ARB ตั้งแต่ช่วงนี้ | บันทึก 3 แบบ: สูตรล่าสุด / หลายผลิตภัณฑ์ / ผลิตภัณฑ์นอกรายการ เปิดโหมดเครื่องบินแล้วบันทึก ปิดโหมดแล้วเห็นข้อมูลขึ้น Firebase Console เลือกอิมิดาโคลพริดต้องเห็นเตือนผึ้งไม่มีวงเล็บ สารที่ `bee_toxicity = high` และ `bee_verified = 0` ในไฟล์ตอนทดสอบต้องเห็นพร้อม "(ข้อมูลยังไม่ยืนยัน)" (เดิมใช้ฟิโพรนิล แต่หลัง Q43 ฟิโพรนิลยืนยันแล้ว) คลอร์ไพริฟอสต้องเห็นคำเตือนสีแดง [ห้ามใช้] แต่บันทึกได้ ทะเบียนหมดต้องเห็นเตือนแต่บันทึกได้ แตะคำเตือน "รอระบุสารออกฤทธิ์" แล้วไปถึงรายการใน S13 ลบแล้วกู้คืนได้ ส่ง "แจ้งปัญหา" เข้า LINE แล้วกลับเข้าแอปเห็น "ส่งข้อความเรียบร้อย" ค้นข้อความทั้งแอปไม่มีคำว่า "ลุง" **ส่ง APK ให้ลุงลองใช้จริงตั้งแต่ช่วงนี้** |
| 2 คำแนะนำกลุ่มสาร (ฟีเจอร์ 2) | 18-23 ธ.ค. | ฟังก์ชันในหัวข้อ 2.1 (รวม `stageOffset`), 2.2 (คำนวณวันจบรุ่น), 2.3 (สายรุ่น การงดใช้รุ่นถัดไป เพดาน 1 ครั้งต่อรุ่น), 2.4 พร้อม unit test ของตัวอย่าง (ก) (ข) และกรณีขอบ, S8, S9, คำเตือนกลุ่มครบเพดาน/งดใช้ใน S3, ปุ่ม "ดูคำแนะนำทั้งหมด" ใน S7 | `flutter test` ผ่าน: ตัวอย่าง (ก) ได้ รุ่นที่ 1 = 28 พ.ย.-11 ธ.ค. ใช้ 3 ครั้ง งดใช้ถึง 25 ธ.ค. ใช้ได้อีกครั้งตั้งแต่ 26 ธ.ค. ตัวอย่าง (ข) ได้ 14 วัน สิ้นสุด 16 ธ.ค. และกรณีเฮกซีไทอะซอกซ์ 4 ธ.ค. ได้งดใช้ถึง 30 ธ.ค. วันจบรุ่นของเพลี้ยไฟพริกทั้ง 4 ระยะตรงกับหัวข้อ 2.2 กรณีขอบ: การสำรวจใหม่ตัดรุ่นกลางทางแต่ไม่ลดช่วงงดใช้, เงียบเกิน 1 รุ่นแล้วเริ่มสายใหม่, ฝืนใช้ในรุ่นที่งดใช้ ด้วงกินใบได้ 30 วันและเพลี้ยหอยเกล็ดมะพร้าวได้ 35 วันพร้อมป้ายค่าประมาณ ในแอป ป้อนการพ่นย้อนหลังแบบตัวอย่าง (ก) แล้วหน้า S8 ตรงตามหัวข้อ 2.6 ค้นทุกหน้าว่าไม่มีคำ IRAC FRAC PHI นอก S9 |
| 2ข แผนสลับกลุ่มสาร (ใหม่ คำตัดสิน 11 ธ.ค. ข้อ 5) | 24-26 ธ.ค. (3 วัน) | `rotation_sequence` ในสคริปต์ (หัวข้อ 1.2), `restIntervals`, `rotationPlan`, `diseasePlan` (หัวข้อ 2.8) พร้อม unit test, S11 โครงแท็บ 2 แท็บ, แท็บ "แผนสลับกลุ่มสาร": ชิปเลือกศัตรูพืช กราฟ 6 สัปดาห์ด้วย `CustomPainter` การ์ดรายการแผน แตะแถบแล้วเลื่อนไปการ์ด | `flutter test` ผ่าน 5 กรณีท้ายหัวข้อ 2.8 (ลำดับสมมติ A B C) และกรณีโรค: กลุ่มที่ `max_consecutive = 1` ไม่ถูกแนะนำสองครั้งติด ในแอป ป้อนการพ่นแบบตัวอย่าง (ก) แล้วแถบทึบ "4 (3/3)" แถบลาย "งด 4" อยู่ในรุ่น 12-25 ธ.ค. เส้นวันนี้อยู่ที่ 9 ธ.ค. เลขกลุ่มอ่านได้ทุกแถบบนจอ Samsung ของลุง การ์ดมีข้อมูลเท่ากราฟ ถ้ายังไม่มี rotation_sequences.csv แท็บขึ้น "ยังไม่มีลำดับการสลับกลุ่มสารสำหรับศัตรูพืชนี้" ไม่ล่ม **ทางถอย: ถ้าถึงสิ้นวันที่ 26 ธ.ค. ยังไม่ผ่าน ตั้ง `HORIZON_GENERATIONS = 2` แล้วไปช่วง 3 ส่วนที่ค้างทำในช่วง 8** |
| 3 บันทึกการสำรวจ (ฟีเจอร์ 3) | 27-29 ธ.ค. | S10 พร้อมแถบเลื่อนระยะ (จำนวนช่องตามแถวระยะในไฟล์ ไอคอนและคำอธิบายเปลี่ยนตามระยะ วันสิ้นสุดรุ่นคำนวณใหม่ทันที ช่องติ๊ก "ไม่ทราบระยะ"), ไอคอนระยะเป็น PNG asset ตามกลุ่มศัตรูพืช, รูป (ย่อ + เก็บใน Firestore), แจ้งเตือนวันติดตามผล, เชื่อมการสำรวจกับ "ศัตรูพืชเป้าหมาย" ใน S3 S8 และชิปใน S11 | บันทึกเพลี้ยไฟพริกแล้วเลื่อนแถบ: ไข่ 22 ธ.ค. ตัวอ่อน 16 ธ.ค. ดักแด้ 10 ธ.ค. ตัวเต็มวัย 22 ธ.ค. พร้อม "ไม่มีข้อมูลระยะนี้ จึงนับเต็มรุ่นจากวันที่พบ เพื่อความปลอดภัย" เพลี้ยไก่แจ้ทุเรียนมีแถบ 3 ช่อง เพลี้ยหอยเกล็ดทุเรียนไม่มีแถบ เพลี้ยจักจั่นและหนอนกินใบต้องเห็นคำว่าค่าประมาณ ไม่มีคำว่านับไม่ได้ "ไร ไม่ทราบระยะ" ต้องนับเต็มรุ่น เลื่อนแถบด้วยถุงมือได้ ตั้งวันที่เครื่องข้ามไปวันติดตามผลแล้วแจ้งเตือนขึ้น รูปขึ้นในเครื่องอื่นที่เข้าบัญชีเดียวกัน |
| 4 สภาพอากาศพรุ่งนี้ (ฟีเจอร์ 4) | 30 ธ.ค.-3 ม.ค. (ลด 1 วัน) | S1 ขั้นระบุตำแหน่ง, ตาราง `weather_rule` จาก docs/weather-rules.md (รวม `delta_t_mode = high_only` และ `rainfree_hours_default = 6`), ชั่วโมงปลอดฝนจาก `rainfast_hours`, เรียก Open-Meteo, ฟังก์ชันตัดสิน (หัวข้อ 3.4) พร้อม unit test จากข้อมูลพยากรณ์ที่บันทึกไว้, แท็บ "สภาพอากาศพรุ่งนี้" S11a-c, งานเบื้องหลัง 19:45 + ลองใหม่ 20:15 เมื่อรอบ 13:00 น. ยังไม่ออก + แจ้งเตือนสำรอง 20:30 | unit test ใช้ตัวอย่าง 1, 1b, 2, 2b, 2c, 3, 3b และค่าขอบใน weather-rules.md หัวข้อ 12 ต้องได้ผลตรงตาราง ยกเว้น Delta T ต่ำที่เปลี่ยนตามคำตัดสิน: ตัวอย่าง 1b ต้องได้ "เหมาะสมต่อการพ่น" Delta T 1.9 ไม่เปลี่ยนระดับ 8.1 ได้ "ควรตรวจสอบอีกครั้ง" ต้องมีกรณีป้ายเวลา: ฝนที่ป้าย s (ก่อนเริ่มพ่น) ไม่ทำให้เลื่อน ฝนที่ป้าย e ทำให้เลื่อน ฝนที่ป้าย e+R นับ ป้าย e+R+1 ไม่นับ (ไม่ใช้ฟ้าคะนองเป็นกรณีทดสอบการเลื่อน) ชั่วโมงปลอดฝน: สารกำจัดแมลงได้ 24 ชม. สารกำจัดเชื้อราที่ไม่มีค่าได้ 6 ชม. ทดสอบบน Samsung จริง 3 คืนติดกัน (เริ่มคืน 30 ธ.ค. ได้ทันทีหลังงานเบื้องหลังเสร็จ ทำคู่กับงานช่วงถัดไป) ตั้งแบตเตอรี่ไม่จำกัด แจ้งเตือนต้องมาก่อน 20:35 ทุกคืน และ `forecast_run_at` เป็นรอบ 13:00 น. อย่างน้อย 2 ใน 3 คืน ปักหมุดโดยไม่เปิด GPS ได้ |
| 5 ค่าใช้จ่าย (ฟีเจอร์ 5) | 4 ม.ค. (ลด 1 วัน) | ราคาใน S5/S13, ค่าต่อถังใน S3/S7, S12, เติมราคาย้อนหลัง | ใส่ราคา 500 บาท ขนาดบรรจุ 1,000 มล. ใช้ 20 มล. ต่อถัง 3 ถัง ต้องได้ 10 บาท/ถัง รวม 30 บาท ขนาดบรรจุเป็นมล. แต่ใส่อัตราเป็นกรัมต้องขึ้น "หน่วยไม่ตรงกัน" รวมเดือนตรงกับผลรวมรายการ |
| 6 คลังภาพ (ฟีเจอร์ 6) | 5 ม.ค. | S14 จาก pest_identification.csv และ pest_images.csv (รูปเป็น asset) ปุ่มดูภาพเปรียบเทียบจาก S10 | เปิดครบ 19 ชนิด ทุกภาพมีที่มา ขนาด APK ไม่เกินราว 60 MB (ตรวจหลังใส่รูปและไอคอนระยะ) |
| 7 เตือนการผสมสาร (ฟีเจอร์ 7) | 6-7 ม.ค. | ฟังก์ชันหัวข้อ 3.3 พร้อม unit test, ข้อความใน S3, S6 ลำดับการผสมสาร | unit test: ทองแดงคอปเปอร์ออกซีคลอไรด์ + อิมิดาโคลพริด → ข้อความรอคำรับรองผู้ผลิต, โพรพาร์ไกต์ + ไวต์ออยล์ → ห้ามผสม, อิมิดาโคลพริด + เฮกซีไทอะซอกซ์ → "ไม่มีข้อมูลสำหรับคู่นี้..." ชีวภัณฑ์ + สารกำจัดแมลง → แยกพ่นเดี่ยว ลำดับใน S6 เรียงผง → น้ำ → อิมัลชัน → สารจับใบ |
| 8 ปิดงาน | 8-9 ม.ค. | ส่งออก CSV, ตรวจข้อความทั้งแอปเทียบ mockup, แก้ปัญหาจาก "แจ้งปัญหา" ของลุง, APK ฉบับส่งมอบ | ติดตั้งทับฉบับเดิมบนเครื่องลุงแล้วข้อมูลเดิมยังอยู่ ไล่รายการตรวจในหัวข้อ 6 ทุกข้อ |

ถ้าช้ากว่าแผน ตัดตามลำดับนี้ (ไม่ตัดฟีเจอร์ แต่ลดความละเอียด): ประกาศเตือนกรมอุตุฯ (ไม่อยู่ในแผนอยู่แล้ว) → แผนสลับกลุ่มสารเหลือ 2 รุ่น (`HORIZON_GENERATIONS = 2`) → ส่งออก CSV → เติมราคาย้อนหลัง → ไอคอนระยะใช้ไอคอนเดียวต่อกลุ่มศัตรูพืช (คำอธิบายระยะยังเปลี่ยนตามแถบ) → หน้าตรวจสอบก่อนพ่น S11c เหลือแค่ปุ่มดูเรดาร์ → ค่าใช้จ่ายแยกตามผลิตภัณฑ์ → แผนโรคพืชในแท็บแผนแสดงเฉพาะการ์ด ไม่วาดจุดในกราฟ

---

## 6. ตรวจทานแบบนี้กับข้อตกลง

| ข้อตรวจ | ผล |
|---|---|
| ฟีเจอร์ 1 บันทึกการพ่น | ข้อมูล: `sprays`, `farm_products`, `product` / ตรรกะ: 2.5 / หน้าจอ: S3 S4 S5 S7 S13 S16 |
| ฟีเจอร์ 2 คำแนะนำกลุ่มสาร | ข้อมูล: `pest_window`, `visual_group`, `recommendation`, `disease_rule` / ตรรกะ: 2.1 2.3 2.4 ตัวอย่าง 2.6 2.7 / หน้าจอ: S8 S9 และคำเตือนใน S3 |
| แผนสลับกลุ่มสาร (คำตัดสิน 11 ธ.ค. ข้อ 5) | ข้อมูล: `rotation_sequence` / ตรรกะ: 2.8 / หน้าจอ: S11 แท็บแรก ทางถอย 2 รุ่นในหัวข้อ 5 |
| ฟีเจอร์ 3 บันทึกการสำรวจ | ข้อมูล: `observations`, `photos`, `pest_stage_offset` (ช่องแถบเลื่อน) / ตรรกะ: 2.1 2.2 / หน้าจอ: S10 |
| ฟีเจอร์ 4 สภาพอากาศพรุ่งนี้ | ข้อมูล: `farms.location`, `spray_plans`, `weather_rule` / ตรรกะ: 3.4 / หน้าจอ: S1 S11 แท็บที่สอง |
| ฟีเจอร์ 5 ค่าใช้จ่าย | ข้อมูล: ราคาใน `farm_products`, snapshot ใน `sprays.items` / ตรรกะ: สูตรใน S12 / หน้าจอ: S5 S12 |
| ฟีเจอร์ 6 คลังภาพศัตรูพืช | ข้อมูล: `pest_identification`, `pest_image` / หน้าจอ: S14 |
| ฟีเจอร์ 7 การผสมสาร | ข้อมูล: `tank_mix_warning` / ตรรกะ: 3.3 / หน้าจอ: S3 S6 |
| แจ้งปัญหา / สารไม่มีทะเบียน / ผึ้ง | S15 + `feedback` + หน้า "ส่งข้อความเรียบร้อย" / 2.5 |
| ภาษาบนจอ (คำตัดสิน 11 ธ.ค. ข้อ 1) | ภาษาแอปมาตรฐานตาม mockup compact (หัวข้อ 3.1) ไม่มีคำว่า "ลุง" บนจอ คำ IRAC FRAC PHI อยู่เฉพาะ S9 S19 และแถวเมนู S21 หน้าอื่นใช้ "สารกลุ่ม 4" "งดใช้" "ต้องสลับกลุ่ม" |
| แบบกระชับและการนำทางใหม่ (Q12, Q20) | หัวข้อ 3.1 กติกาแบบกระชับ, S2 แบบใหม่, แถบล่าง 5 ปุ่ม, S0x S18 S19 S20 S21, S16 ซ่อนในเมนู |
| ระยะห่างการพ่นและจำนวนครั้งต่อรุ่น (Q21, Q22, Q24–Q29) | ข้อมูล: `spray_interval`, `pest_settings` / ตรรกะ: 2.9 / หน้าจอ: S11 S18 S20 S2 S17 S9 |
| เฮกซีไทอะซอกซ์ 2 ครั้งต่อ 365 วัน (Q27) | 2.3 `aiYearStatus` ค่าจาก `max_per_year` นับย้อนหลัง 365 วัน |
| ผึ้งช่วงดอกบาน (Q30) | 2.5 แถบแดง เตือนเท่านั้น `farms.flowering_periods` ตั้งใน S17 |
| รากเน่าโคนเน่า / จุลินทรีย์ (Q17, Q23) | 2.4 2.10 `reminder_rules` kind `wound_check`, `sprays.method` |
| 8 กลุ่มไม่มีคำแนะนำสาร / ชนิดใกล้เคียง (Q15, Q16) | 2.8 ย่อหน้าเพิ่ม S8 S10 S11 |
| ปฏิทินงานสวน (Q18, Q19) | 2.10 S20 `calendar_entries` `reminder_rules` ให้น้ำ/ใส่ปุ๋ยไม่คำนวณ |
| การนำทาง (คำตัดสิน 11 ธ.ค. ข้อ 4) | S2 → S17 ปุ่ม "การตั้งค่า" / S2 ป้าย "ยังไม่มีผลิตภัณฑ์สารกลุ่ม N" → S13 (Q33) / S3 คำเตือน "รอระบุสารออกฤทธิ์" → S13 และ S17 → S13 / S7 "ดูคำแนะนำทั้งหมด" → S8 / S15 → LINE → "ส่งข้อความเรียบร้อย" |
| คำตัดสินเจ้าของ 9 ธ.ค. และ 11 ธ.ค. 2569 | ครบ 10 + 7 ข้อ + Q12–Q35 + Q42 ตารางหัวข้อ 7.1 บอกหัวข้อที่รองรับแต่ละข้อ |
| ตารางงาน (Q31) | ทางเลือก ค ส่ง 2 รอบ 9 ม.ค. และ 25 ม.ค. 2570 หัวข้อ 5 |
| บริการรายเดือน | ไม่มี (หัวข้อ 4) |
| ไม่มีสัญญาณ | ไม่ได้ออกแบบให้ใช้แบบไม่มีอินเทอร์เน็ต การบันทึกที่ค้างตอนสัญญาณหลุดเป็นความสามารถในตัวของ Firestore เท่านั้น พยากรณ์ต้องใช้อินเทอร์เน็ต |
| หลายบทบาท | ไม่มี ผู้ใช้คนเดียว `roles` เก็บไว้เผื่ออนาคตเท่านั้น |
| ตำแหน่งสวน | ลุงเลื่อนหมุดเองและต้องกดยืนยัน ไม่ใช้ GPS ตอนเปิดหน้า |
| นอกขอบเขตรุ่นแรก | ไม่มีนับถอยหลังวันห้ามเก็บเกี่ยว ทะเบียนต้น การคำนวณน้ำและปุ๋ยทางดิน (มีแค่บันทึกเองและรอบเตือนที่ตั้งเอง) การคำนวณระยะดอกผล (มีแค่ช่วงดอกบานที่ผู้ใช้ตั้ง) GAP การขาย บัญชีกำไรขาดทุน พ่นบางส่วน ระยะห่างแยกตามกลุ่มสารของเพลี้ยจักจั่น แผนสลับกลุ่มสารไม่บอกอัตราการใช้ |
| ข้อมูลวิชาการ | ทุกค่ามาจาก data/ หรือ docs/weather-rules.md ของ fon ช่องที่ไม่มีเขียนว่ารอค่า |

---

## 7. เรื่องที่ต้องตัดสินใจ และข้อมูลที่ต้องขอ

### 7.1 เรื่องที่ต้องตัดสินใจ

**ตัดสินแล้ว 9 ธ.ค. 2569** (เจ้าของ)
| ข้อ | คำตัดสิน | หัวข้อที่รองรับ |
|---|---|---|
| 1 | กติกา 3 ครั้งต่อรุ่นแบบเข้ม: ใช้กลุ่มเดียวกันครบ 3 ครั้งในรุ่นหนึ่งแล้ว ต้องเว้นกลุ่มนั้นทั้งรุ่นถัดไป ตามข้อความกรมฯ "แล้วในช่วงเวลาถัดมาจะต้องหลีกเลี่ยงการใช้สารกลุ่มเดิมซ้ำกันกับสารที่ใช้ในช่วงอายุขัยแรก" นับเป็นรุ่นต่อกัน ไม่ใช้หน้าต่างเลื่อน ตัวอย่าง (ก) ใช้กลุ่ม 4 ได้อีก 26 ธ.ค. 2569 | 2.3, 2.6, 2.7, S3, S8, S9 |
| 2 | ใช้ offline persistence ของ Firestore ไม่ทำฐานข้อมูลในเครื่องแยก | 1.1 ข้อ 2, 4 |
| 3 | รูปย่อด้านยาว 1024 พิกเซล เก็บใน Firestore ไม่ผูกบัตร (อยู่บน Spark) | 1.3 `photos`, 4 |
| 4 | แผนที่ OpenStreetMap มีปุ่ม "ฉันอยู่ที่สวนตอนนี้" | S1, 4 |
| 5 | "ต่อปี" ในกติกาโรค = 365 วันย้อนหลังจากวันนี้ | 2.4 |
| 6 | สารห้ามใช้ตามกฎหมาย เช่น คลอร์ไพริฟอส บันทึกได้ แต่เตือนสีแดงชัดเจน | 2.5, 3.1, S3 |
| 7 | สารที่ข้อมูลผึ้งยังไม่ยืนยัน เตือนพร้อมข้อความ "(ข้อมูลยังไม่ยืนยัน)" | 1.2, 2.5, 2.6 |
| 8 | ระยะที่เห็นเลื่อนวันจบรุ่น: วันจบรุ่น = วันที่เห็น + (ความยาวรุ่น − `days_from_gen_start` ของระยะนั้น) ช่องว่าง = นับเต็มรุ่น | 1.2, 1.3, 2.1, 2.2, 2.3, 2.7, S10 |
| 9 | ศัตรูพืชที่ไม่มีค่ารุ่นใช้แถวค่าประมาณ (`is_estimate = 1`) ขึ้นป้าย "ค่าประมาณ" ห้ามขึ้นว่า "นับรอบไม่ได้" | 1.2, 2.1, S8, S10 |
| 10 | ใช้รูปกรมฯ ในต้นแบบที่ส่งให้ลุงคนเดียวได้ ก่อนขายต้องขออนุญาตหรือถ่ายรูปเอง | S14 |

**ตัดสินแล้ว 11 ธ.ค. 2569** (เจ้าของ)
| ข้อ | คำตัดสิน | หัวข้อที่รองรับ |
|---|---|---|
| 1 | ภาษาบนจอเป็นภาษาแอปมาตรฐาน สุภาพ ตาม docs/mockup/v1-mockup.html แทนกติกา "ภาษาชาวสวน" ("สารกลุ่ม 4" "ผลิตภัณฑ์" "งดใช้" "ต้องสลับกลุ่ม" สถานะอากาศ "เหมาะสมต่อการพ่น / ควรตรวจสอบอีกครั้ง / ไม่แนะนำให้พ่น" เวลาแบบ 06:00–08:00 น. ชื่อหน้า 16 ชื่อ) ไม่มีคำว่า "ลุง" บนจอ IRAC/FRAC/PHI เฉพาะหน้าข้อมูลเพิ่มเติม ข้อความเตือนท้าย "ข้อมูลในแอปใช้ประกอบการตัดสินใจเท่านั้น โปรดปฏิบัติตามฉลากและคำแนะนำของเจ้าหน้าที่เกษตร" | 3.1, จอตัวอย่างทุกหน้า, 2.3-2.7, 3.3, 3.4 |
| 2 | อากาศ: `delta_t_mode` = Delta T ต่ำกว่า 2 ไม่นับ ขึ้น "ควรตรวจสอบอีกครั้ง" เฉพาะเกิน 8 / `rainfree_hours_default` = 6 ชม. ใช้กับสารกำจัดเชื้อราที่ไม่มีค่า สารกำจัดแมลงและไร 24 ชม. ตามข้อมูล | 1.2, 3.4, S11, 5 ช่วง 4 |
| 3 | วิธีนับวันจบรุ่น: "วันจบรุ่น" = วันแรกของรุ่นถัดไป จอแสดงวันก่อนหน้า 1 วัน การสำรวจใหม่ไม่ลดช่วงงดใช้ | 1.3, 2.2, 2.3 |
| 4 | การนำทาง: ปุ่ม "การตั้งค่า" บนหน้าหลักข้างปุ่มแจ้งปัญหา / เข้าผลิตภัณฑ์ของฉันจากคำเตือน "รอระบุสารออกฤทธิ์" ในบันทึกการพ่นสาร และจากการตั้งค่า / "ดูคำแนะนำทั้งหมด" ในบันทึกสำเร็จไปคำแนะนำกลุ่มสาร / หลังแจ้งปัญหาผ่าน LINE กลับเข้าแอปขึ้น "ส่งข้อความเรียบร้อย" | 2.5, S2, S3, S7, S13, S15, S17, v1-flow-and-screens.md |
| 5 | ขยายขอบเขต: S11 วางแผนพ่นสาร มี 2 แท็บ "แผนสลับกลุ่มสาร" (แท็บแรก แผนล่วงหน้า 3 รุ่นต่อศัตรูพืช ลำดับจาก rotation_sequences.csv กราฟ 6 สัปดาห์ + การ์ด) และ "สภาพอากาศพรุ่งนี้" ทางถอย 2 รุ่นถ้าไม่ทัน 9 ม.ค. 2570 | 1.2, 1.3, 2.8, S11, 4, 5 ช่วง 2ข |
| 6 | S10 เลือกระยะด้วยแถบเลื่อน จำนวนช่องตามระยะในไฟล์ ไอคอน (asset ตามกลุ่มศัตรูพืช) และคำอธิบายเปลี่ยนตามระยะ วันสิ้นสุดรุ่นคำนวณใหม่ทันที มีช่องติ๊ก "ไม่ทราบระยะ" ระยะที่ไม่มีค่านับเต็มรุ่นพร้อมบรรทัด "ไม่มีข้อมูลระยะนี้ จึงนับเต็มรุ่นจากวันที่พบ เพื่อความปลอดภัย" | 1.2, 2.2, S10, 4, 5 ช่วง 3 |
| 7 | ค่ารุ่น: ด้วงที่ไม่มีค่ารุ่นใช้ 30 วัน เพลี้ยหอยเกล็ดมะพร้าว 35 วัน (durian-expert แก้ในไฟล์ แอปอ่านจากไฟล์) | 2.1, S8, S10, 5 ช่วง 2 |

**ตัดสินแล้ว 11 ธ.ค. 2569 รอบ Q12–Q30** (เจ้าของตอบ "ใช่ทั้งหมด")
| ข้อ | คำตัดสิน | หัวข้อที่รองรับ |
|---|---|---|
| Q12 | แบบหลักคือ mockup compact: สถานะก่อน รายละเอียดกดดู ไอคอนแทนประโยค ข้อควรระวังแสดงครั้งแรกครั้งเดียว | 3.1, S0x, v1-flow-and-screens.md |
| Q13 | rotation_sequences: `;` = เลือกได้ `+` = สูตรผสม | 1.2, 2.8 |
| Q15 | ชนิดในกลุ่มภาพเดียวกันใช้ลำดับเดียวกัน ป้าย "อ้างอิงจากชนิดใกล้เคียง" | 2.8 |
| Q16 | 8 กลุ่มไม่มีคำแนะนำสาร แสดงวิธีไม่ใช้สาร ไม่วาดแผน | 2.8, S10, S11 |
| Q17 | จุลินทรีย์รากเน่าแยกจากลำดับสลับ "ใช้เสริมได้ต่อเนื่อง" | 2.4, 2.10 |
| Q18 | เพิ่มหน้า ภาพรวมการพ่นสาร (รวมประวัติ) / กลุ่มสาร + ตารางสาร / ปฏิทินงานสวน | S18 S19 S20, 2.10 |
| Q19 | ปฏิทิน: พ่นสารมาจากแผนอัตโนมัติ ให้น้ำ/ใส่ปุ๋ยบันทึกเองหรือตั้งรอบเตือนเอง ไม่คำนวณ (คำนวณไว้รุ่น 2) | 1.3, 2.10 |
| Q20 | หน้าหลักใหม่ + แถบล่าง 5 ปุ่ม + หน้าเพิ่มเติม | S2, S21, 3.1 |
| Q21 | ตั้ง "ปกติพ่นทุกกี่วัน" ต่อศัตรูพืชได้ ป้าย "ค่าที่ตั้งเอง" | 1.3 `pest_settings`, 2.9, S17 |
| Q22 | เพลี้ยไก่แจ้ 14 วัน (กรมฯ 2566) | 2.9 |
| Q23 | รากเน่าโคนเน่าเป็นงานปฏิทิน "ตรวจแผลและทาซ้ำ" ทุก 7 วันจนแผลแห้ง ไม่อยู่ในแผนพ่น / ไม่มีระยะห่าง → "ไม่มีคำแนะนำระยะห่าง โปรดดูฉลาก" | 2.9, 2.10 |
| Q24 | คอลัมน์ข้อมูลเป็น "ต่อการระบาด" แอปคำนวณจำนวนครั้งต่อรุ่น = min(3, ความยาวรุ่น / ระยะห่าง) | 2.9 |
| Q26 | ระยะห่างตามเอกสารสั้นกว่าค่าวงจรชีวิต: ใช้ค่าเอกสาร บังคับเปลี่ยนกลุ่มหลังครบ 3 ครั้ง | 2.9 |
| Q27 | เฮกซีไทอะซอกซ์ไม่เกิน 1 ครั้งต่อรุ่นและไม่เกิน 2 ครั้งต่อปี | 2.3 |
| Q28 | ราแป้ง 7 วันเฉพาะกำมะถัน สารอื่นให้ตั้งเอง | 2.9 |
| Q29 | เพลี้ยจักจั่น 7 วันค่าเดียว (แยกตามกลุ่มสารไว้รุ่น 2) | 2.9 |
| Q30 | ระยะดอกบาน + สารพิษต่อผึ้ง แถบแดง 1 บรรทัด เตือนเท่านั้น | 2.5, S17 |
| Q14, Q25 | durian-expert เติมระยะห่างการพ่น (ทำแล้ว = spray_intervals.csv) | 1.2 |

**ตัดสินแล้ว 11 ธ.ค. 2569 รอบ Q31–Q43** (เจ้าของตอบ "ใช่ทั้งหมด" เฉพาะข้อที่เกี่ยวกับ dev)
| ข้อ | คำตัดสิน | หัวข้อที่รองรับ |
|---|---|---|
| Q31 | ทางเลือก ค แบ่งส่ง 2 รอบ: รอบ 1 วันที่ 9 ม.ค. 2570 รอบ 2 วันที่ 25 ม.ค. 2570 | 5, 8 |
| Q32 | รุ่นที่ไม่มีวันพ่นกลุ่มนั้นในแผน นับเป็นช่วงเว้นของกลุ่มนั้น (ไม่นับว่าใช้) ตามข้อสมมติที่ dev ปรับ | 2.8, 2.9, v1-flow-and-screens.md หัวข้อ 6 |
| Q33 | ป้าย "ยังไม่มีผลิตภัณฑ์สารกลุ่ม N" บนหน้าหลักพาไป S13 ผลิตภัณฑ์ของฉัน (ไม่ใช่ S19) | S2, S13, S19 |
| Q34 | ผู้ใช้ตั้งช่วงดอกบานเองใน S17 | 2.5, S17 |
| Q35 | การ์ดพ่นครั้งถัดไปรวมการพ่นที่ห่างกันไม่เกิน 2 วัน (ค่าแสดงผล) | 2.9, S2 |
| Q42 | โรคที่ไม่มีระยะห่างจากเอกสาร ผู้ใช้ตั้งเอง แสดงค่าจากพืชอื่นเป็นคำแนะนำใต้ช่อง เช่น "พืชอื่นใช้ 7–10 วัน (ยังไม่มีข้อมูลในทุเรียน)" คอลัมน์ `hint_interval_text_th` | S17, 5 รอบ 2 |

**ยังเปิด**
1. ข้อความหน้า S0x / S19 ต้องให้เจ้าของอ่านยืนยันก่อนใส่ ARB
2. ชื่อแอปบนจอ (ร่างและ mockup ใช้ "สมุดพ่นยา สวนทุเรียน")
3. การแสดง `bee_toxicity = moderate` (เช่น เบโนมิล ฟลูทริอาฟอล): ตอนนี้ไม่เตือน เพราะแถบผึ้งใช้เฉพาะ high ถ้าเจ้าของต้องการไอคอนผึ้งแบบเบาให้แจ้ง
4. **ถ้าวันหนึ่งจะขาย** (ไม่กระทบต้นแบบ): Open-Meteo ฟรีเฉพาะไม่ใช่การค้า และ OSM บอกว่าบริการเชิงการค้าอาจถูกตัด ต้องวางงบแผนเสียเงินตอนนั้น รูปในคลังต้องขออนุญาตหรือถ่ายเองก่อน (ข้อ 10) และถ้าต้องการรูปเต็มขนาดต้องย้ายไป Cloud Storage บน Blaze

### 7.2 ข้อมูลที่ต้องขอ
- **durian-expert**: ไรสี่ขา/ไรขาว (12 วันตามหมายเหตุของกรมฯ) ควรเพิ่มใน pests.csv ไหม
- ~~rotation_sequences.csv~~ ได้แล้ว 11 ธ.ค. / ~~ระยะห่างการพ่น~~ ได้แล้ว (spray_intervals.csv) / ~~คำอธิบายระยะ~~ ได้แล้ว (`stage_desc_th` 24 จาก 34 แถว)
- ~~ระยะห่างเพลี้ยไก่แจ้ 14 วัน เพลี้ยจักจั่น 7 วัน `applies_to_active_ingredient_ids` `max_per_year`~~ durian-expert ทำแล้วหรือกำลังทำ 11 ธ.ค.
- **durian-expert**: ยืนยันว่า `stage_desc_th` ที่ว่าง 10 แถวตั้งใจเว้น (แอปจะแสดงชื่อระยะอย่างเดียว)
- **ya**: data/uncle_products.csv ใช้คอลัมน์เดียวกับ registered_products.csv ได้เลย และขอเพิ่ม `pack_size`, `pack_unit` ถ้าอ่านจากฉลากได้ แอปจะใช้เติมขนาดขวดให้ลุง
- **ลุง (ถามตอนส่ง APK แรก)**: ขนาดถังและเครื่องพ่น ช่วงเวลาที่มักพ่น และรุ่นโทรศัพท์ Samsung (ดูว่า Android รุ่นไหน)
---

## 8. ทางเลือกตารางงาน (เจ้าของเลือกทางเลือก ค แล้ว คำตัดสิน Q31, 11 ธ.ค. 2569)

**ผล: ใช้ทางเลือก ค แบ่งส่ง 2 รอบ รอบ 1 วันที่ 9 ม.ค. 2570 รอบ 2 วันที่ 25 ม.ค. 2570 ตารางที่ใช้จริงอยู่ในหัวข้อ 5** ทางเลือก ก และ ข ด้านล่างเก็บไว้เป็นบันทึกการตัดสินใจ

ประเมิน 11 ธ.ค. 2569 โดย dev ยังไม่มีโค้ด หน่วยเป็นวันทำงานของ dev 1 คน (รวมวันหยุดปีใหม่เหมือนแผนเดิม) เริ่มเขียนโค้ดได้เร็วสุด 12 ธ.ค. 2569 เพราะ 10–11 ธ.ค. ใช้ไปกับการแก้แบบ (แผนเดิมเริ่ม 10 ธ.ค.)

### 8.1 ประเมินใหม่ทีละช่วง

| ช่วง | เดิม (วัน) | ใหม่ (วัน) | งานที่เพิ่มจาก Q12–Q30 |
|---|---|---|---|
| 0 ฐาน | 3 | 3.5 | โครงแถบล่าง 5 ปุ่ม + S21, S0x, สคริปต์อ่าน spray_intervals และแยก `;` `+` `role` พร้อมข้อตรวจใหม่ |
| 1 บันทึกการพ่น | 5 | 5.5 | ป้ายสถานะแบบพับ, `method`, ช่วงดอกบานใน S17 + แถบแดงผึ้ง, S16 ใช้แถวร่วมกับ S18 |
| 2 คำแนะนำกลุ่มสาร | 6 | 7 | เพดาน 365 วันรายสาร, จุลินทรีย์ไม่นับ, 8 กลุ่มไม่มีสาร + วิธีไม่ใช้สาร, ป้ายชนิดใกล้เคียง พร้อม unit test |
| 2ข แผนสลับกลุ่มสาร | 3 | 5 | `intervalFor` `perGeneration` `planDates` บังคับเปลี่ยนกลุ่ม วันพ่นของโรค ค่าที่ตั้งเอง (`pest_settings` + จอตั้ง) แถวพับแบบ compact |
| 3 บันทึกการสำรวจ | 3 | 3 | คำอธิบายระยะมีในไฟล์แล้ว ไม่เพิ่ม |
| 4 สภาพอากาศพรุ่งนี้ | 5 | 5 | ไม่เพิ่ม (จอแบบไอคอนเท่าเดิม) |
| 5 ค่าใช้จ่าย | 1 | 1 | |
| 6 คลังภาพ | 1 | 1 | |
| 7 การผสมสาร | 2 | 2 | |
| ใหม่ S18 ภาพรวม + หน้าหลักแบบใหม่ | 0 | 2 | ตาราง "ใช้ได้อีกกี่ครั้ง" แผนที่เหลือ การ์ดพ่นครั้งถัดไป อากาศย่อ เรื่องที่ต้องรู้ |
| ใหม่ S20 ปฏิทิน + รอบเตือน + ตรวจแผล | 0 | 2.5 | ตารางเดือน, แผ่นบันทึกให้น้ำ/ใส่ปุ๋ย, `reminder_rules` + แจ้งเตือน, `wound_check` |
| ใหม่ S19 กลุ่มสาร + ตารางสาร | 0 | 1 | |
| 8 ปิดงาน | 2 | 2 | |
| **รวม** | **31** | **40.5** | งานเพิ่ม 9.5 วัน |

วันที่มีจริง 12 ธ.ค. 2569 – 9 ม.ค. 2570 = **29 วัน** งานใหม่ทั้งหมด 40.5 วัน **เกินแผนประมาณ 12 วัน (11.5) และยังไม่มีวันสำรอง** สาเหตุ: งานเพิ่ม 9.5 วัน + เริ่มช้ากว่าแผน 2 วัน ตัวเลขนี้มีความคลาดเคลื่อนราว ±3 วัน จุดเสี่ยงที่สุดคือช่วง 2 2ข (ตรรกะหลายชั้น) และช่วง 4 (ต้องทดสอบงานเบื้องหลังบน Samsung จริง 3 คืน)

### 8.2 ทางเลือก

**ทางเลือก ก: ทำครบทุกอย่าง เลื่อนวันส่งเป็น 24 ม.ค. 2570**
- ลำดับ: ช่วง 0 (12–15 ธ.ค.) → 1 (15–20 ธ.ค.) → 2 (21–27 ธ.ค.) → 2ข (28 ธ.ค.–1 ม.ค.) → 3 (2–4 ม.ค.) → 4 (5–9 ม.ค.) → S18 + หน้าหลัก (10–11 ม.ค.) → S20 (12–14 ม.ค.) → S19 (15 ม.ค.) → 5, 6, 7 (15–19 ม.ค.) → 8 (20–21 ม.ค.) → สำรอง 3 วัน → ส่ง 24 ม.ค.
- ข้อดี: ได้ทุกอย่างที่ตัดสินแล้ว มีวันสำรอง 3 วัน ลุงยังได้ APK ทดลองตั้งแต่จบช่วง 1 (ประมาณ 20 ธ.ค.) และได้ฉบับใหม่ทุกช่วง
- ข้อเสีย: ผิดสัญญา "ต้นแบบเสร็จใน 1 เดือน" ไป 15 วัน ถึง 9 ม.ค. ลุงยังไม่มีหน้าหลักแบบใหม่ ปฏิทิน ค่าใช้จ่าย คลังภาพ และคำเตือนการผสม

**ทางเลือก ข: ส่ง 9 ม.ค. 2570 ด้วยขอบเขตเดิมก่อน Q12 งานใหม่ทั้งหมดเลื่อนไปรุ่น 2**
- ทำตามตารางหัวข้อ 5 เดิม (หน้าหลักแบบเดิม ไม่มี S18 S19 S20 แผนไม่มีวันพ่น) แต่ใช้คำและการพับแบบ compact เท่าที่ไม่เพิ่มเวลา ยังขาด 2 วันจากการเริ่มช้า จึงต้องใช้ทางถอยเดิม: แผน 2 รุ่น + ส่งออก CSV + ไอคอนระยะไอคอนเดียวต่อกลุ่ม
- ข้อดี: ส่งตรงวัน ขอบเขตเดิมที่ประเมินมาแล้ว
- ข้อเสีย: ไม่มีวันสำรองเลย สิ่งที่เจ้าของเพิ่งตัดสิน (หน้าหลักใหม่ แถบล่าง ปฏิทิน ภาพรวม ระยะห่างและวันพ่น) ไม่อยู่ในต้นแบบ ลุงเห็นหน้าตาที่ต่างจาก mockup compact ที่เจ้าของเลือก ต้องรื้อหน้าหลักและการนำทางอีกรอบในรุ่น 2

**ทางเลือก ค: แบ่งส่ง 2 รอบ รอบ 1 วันที่ 9 ม.ค. "วงจรก่อนพ่น" รอบ 2 วันที่ 25 ม.ค. ส่วนที่เหลือ**
- รอบ 1 (12 ธ.ค.–8 ม.ค. 27.5 วัน + สำรอง 1 วัน): ช่วง 0 → 1 → 2 → 2ข (แผน 2 รุ่น มีวันพ่น ยังไม่มีจอตั้งค่าที่ตั้งเอง) → 4 สภาพอากาศ (1–5 ม.ค. ทดสอบ 3 คืนจบก่อนส่ง) → S18 + หน้าหลักใหม่แบบไม่มีงานสัปดาห์นี้และค่าสาร → ปิดงานรอบ 1 รอบนี้ตอบปัญหาของลุง 2 ข้อหลัก คือดื้อยา (คำแนะนำ + แผนมีวันพ่น) และฝนชะ (อากาศ) พร้อมบันทึกการพ่น การนับรุ่นตั้งต้นจากวันพ่นได้โดยไม่ต้องมีหน้าสำรวจ (หัวข้อ 2.3)
- รอบ 2 (10–25 ม.ค. 16 วันรวมสำรอง 2 วัน): บันทึกการสำรวจ S10 → ปฏิทิน S20 + งานสัปดาห์นี้บนหน้าหลัก + ตรวจแผล → แผน 3 รุ่นและค่าที่ตั้งเอง → S19 → ค่าใช้จ่าย → คลังภาพ → การผสมสาร → ปิดงาน
- ข้อดี: 9 ม.ค. ลุงได้ของที่ใช้ทุกครั้งที่พ่น ตามแบบ compact ที่เจ้าของเลือก ไม่ต้องรื้อภายหลัง รอบ 2 เป็นหน้าที่แยกจากกัน เพิ่มทีละหน้าได้โดยไม่กระทบรอบ 1
- ข้อเสีย: 9 ม.ค. ยังไม่มีการบันทึกการสำรวจ (ระยะแมลงที่เห็นยังไม่เลื่อนวันจบรุ่น รุ่นนับจากวันพ่นอย่างเดียว) ไม่มีค่าใช้จ่าย คลังภาพ และคำเตือนการผสมที่เจ้าของชอบ สำรองรอบ 1 มีแค่ 1 วัน ถ้าช่วง 2 หรือ 2ข ช้า ต้องย้าย S18 ไปรอบ 2

**dev แนะนำ ทางเลือก ค** เพราะรักษาวันส่ง 9 ม.ค. สำหรับส่วนที่ตอบปัญหาหลักของลุง ใช้หน้าตาแบบที่เจ้าของเลือกแล้วจึงไม่ต้องรื้อ และงานรอบ 2 แยกเป็นหน้า ๆ ลดความเสี่ยงที่งานหนึ่งช้าแล้วลากทั้งหมด ถ้าเจ้าของเห็นว่าคำเตือนการผสมสำคัญกว่าภาพรวม S18 สลับกันได้ (ใช้เวลาใกล้กัน 2 วัน) ถ้าเจ้าของต้องการให้ลุงได้ทุกอย่างพร้อมกันในครั้งเดียว ทางเลือก ก ใช้เวลารวมเท่ากัน

เจ้าของเลือกทางเลือก ค แล้ว (Q31) dev เริ่มช่วง 0 ได้ทันทีที่เครื่องมือพร้อม (หัวข้อ 5 ข้อควรรู้)
