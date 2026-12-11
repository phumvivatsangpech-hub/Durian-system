# -*- coding: utf-8 -*-
"""Build the durian pest / active-ingredient reference CSVs.
Usage: python build_data.py OUTPUT_DIR
Every value below was transcribed from a source that was opened on 2026-12-08 or 2026-12-09
(see SOURCES, accessed_date). Sentences tagged [จากความจำ ยังไม่ได้ยืนยัน] or [อนุมาน] are not from a source.
"""
import csv, io, os, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
ACCESSED = "2026-12-08"

V = "ยืนยันจากแหล่งที่เปิดอ่าน"
M = "จากความจำ ยังไม่ได้ยืนยัน"
C = "แหล่งข้อมูลขัดแย้งกัน"
MEM = "[จากความจำ ยังไม่ได้ยืนยัน]"
INF = "[อนุมาน]"

D62 = "doa_disease_2562"
I62 = "doa_insect_2562"
S66 = "doa_safe_2566"
O8 = "doa_oard8_2563"

# ---------------------------------------------------------------- sources
SOURCES = [
    (D62, "สำนักวิจัยพัฒนาการอารักขาพืช กรมวิชาการเกษตร", "2562",
     "เอกสารวิชาการ โรคทุเรียน (การจัดการองค์ความรู้ ปีงบประมาณ 2562)",
     "กรมวิชาการเกษตร กระทรวงเกษตรและสหกรณ์ กรุงเทพฯ",
     "https://www.doa.go.th/plprotect/wp-content/uploads/2023/04/6.2_เอกสารวิชาการ-โรคทุเรียน2562.pdf", ACCESSED),
    (I62, "สำนักวิจัยพัฒนาการอารักขาพืช กรมวิชาการเกษตร", "2562",
     "เอกสารวิชาการ แมลง-ไร ศัตรูทุเรียน (ISBN 978-974-436-932-1, 88 หน้า)",
     "กรมวิชาการเกษตร กระทรวงเกษตรและสหกรณ์ กรุงเทพฯ (เปิดอ่านจากสำเนาบนคลังทรัพยากรการศึกษาแบบเปิด oer.learn.in.th)",
     "https://oer.learn.in.th/search_detail/ZipDownload/166676", ACCESSED),
    (S66, "สำนักวิจัยพัฒนาการอารักขาพืช กรมวิชาการเกษตร (ศรีจำนรรจ์ ศรีจันทรา และ พฤทธิชาติ ปุญวัฒโท หัวหน้าโครงการ)", "2566",
     "เอกสารวิชาการ คำแนะนำการป้องกันกำจัดแมลง-สัตว์ศัตรูพืชอย่างปลอดภัย...จากงานวิจัย ปี 2566 (ทุเรียน หน้า 85-87)",
     "กรมวิชาการเกษตร กระทรวงเกษตรและสหกรณ์",
     "https://www.doa.go.th/plprotect/wp-content/uploads/2023/12/คำแนะนำการใช้สารฆ่าแมลงสัตว์ศัตรูพืชอย่างปลอดภัย.pdf", ACCESSED),
    (O8, "สำนักวิจัยและพัฒนาการเกษตรเขตที่ 8 กรมวิชาการเกษตร", "2563",
     "การผลิตทุเรียนภาคใต้ตอนล่าง (โรคของทุเรียน หน้า 51-60 แมลงศัตรูของทุเรียน หน้า 61-76) หมายเหตุ: ไม่พบปีพิมพ์บนปก ปี 2563 มาจากวันที่อัปโหลดและเอกสารอ้างอิงภายในเล่ม",
     "กรมวิชาการเกษตร กระทรวงเกษตรและสหกรณ์",
     "https://doa.go.th/oard8/wp-content/uploads/2020/09/การผลิตทุเรียนภาคใต้ตอนล่างn.pdf", ACCESSED),
    ("irac_moa_v11_5_2026", "IRAC International MoA Working Group (Insecticide Resistance Action Committee)", "2026",
     "Mode of Action Classification Scheme, Version 11.5, February 2026",
     "IRAC / CropLife International",
     "https://irac-online.org/documents/moa-classification", ACCESSED),
    ("frac_code_list_2026", "FRAC (Fungicide Resistance Action Committee)", "2026",
     "FRAC Code List 2026: Fungal control agents sorted by cross-resistance pattern and mode of action (last update May 2026)",
     "FRAC / CropLife International",
     "https://www.frac.info/media/s1zfrjqa/frac-code-list-2026.pdf", ACCESSED),
    ("moi_haz_list_2556", "กระทรวงอุตสาหกรรม", "2556",
     "ประกาศกระทรวงอุตสาหกรรม เรื่อง บัญชีรายชื่อวัตถุอันตราย พ.ศ. 2556 ลงวันที่ 28 สิงหาคม 2556 (บัญชี 1 ที่กรมวิชาการเกษตรรับผิดชอบ)",
     "ราชกิจจานุเบกษา (สำเนาบนเว็บไซต์สำนักควบคุมพืชและวัสดุการเกษตร กรมวิชาการเกษตร)",
     "http://www.doa.go.th/ard/wp-content/uploads/2019/11/HAMOI01_B.E.-2556.pdf", ACCESSED),
    ("moi_haz_list6_2563", "กระทรวงอุตสาหกรรม", "2563",
     "ประกาศกระทรวงอุตสาหกรรม เรื่อง บัญชีรายชื่อวัตถุอันตราย (ฉบับที่ 6) พ.ศ. 2563 ลงวันที่ 15 พฤษภาคม 2563 มีผล 1 มิถุนายน 2563 (คลอร์ไพริฟอส คลอร์ไพริฟอส-เมทิล พาราควอต เป็นวัตถุอันตรายชนิดที่ 4)",
     "ราชกิจจานุเบกษา เล่ม 137 ตอนพิเศษ 117 ง วันที่ 19 พฤษภาคม 2563",
     "http://www.doa.go.th/ard/wp-content/uploads/2020/05/HAMOI05_sixth-Edition-B.E.-2563.pdf", ACCESSED),
    ("moi_haz_list8_2568", "กระทรวงอุตสาหกรรม", "2568",
     "ประกาศกระทรวงอุตสาหกรรม เรื่อง บัญชีรายชื่อวัตถุอันตราย (ฉบับที่ 8) พ.ศ. 2568 ลงวันที่ 4 มิถุนายน 2568",
     "ราชกิจจานุเบกษา เล่ม 142 ตอนพิเศษ 240 ง วันที่ 7 กรกฎาคม 2568",
     "https://ratchakitcha.soc.go.th/documents/74705.pdf", ACCESSED),
    ("doa_ard_haz_index", "สำนักควบคุมพืชและวัสดุการเกษตร กรมวิชาการเกษตร", "2569",
     "หน้ารวมประกาศกระทรวงอุตสาหกรรม เรื่อง บัญชีรายชื่อวัตถุอันตราย ฉบับ พ.ศ. 2556 ถึงฉบับที่ 8 พ.ศ. 2568 (ดาวน์โหลดและค้นชื่อสารครบทั้ง 8 ฉบับ ฉบับล่าสุดที่หน้านี้แสดงคือฉบับที่ 8)",
     "เว็บไซต์กรมวิชาการเกษตร (ปีที่ระบุคือปีที่หน้าเว็บปรับปรุงล่าสุดตามวันที่ของไฟล์แนบ)",
     "https://www.doa.go.th/ard/?page_id=67", ACCESSED),
    ("kkaj_fusarium_dieback_2563", "รัติยา พงศ์พิสุทธา, ชัยณรงค์ รัตนกรีฑากุล, สัณฐิติ บินคาเดอร์, กนกพร ฉัตรไชยศิริ, พัชรี บุญเรืองรอด", "2563",
     "การตรวจสอบเชื้อราสาเหตุของโรคกิ่งแห้งของทุเรียน (อ่านเฉพาะหน้าบทคัดย่อ)",
     "วารสารแก่นเกษตร 48(4): 703-714",
     "https://li01.tci-thaijo.org/index.php/agkasetkaj/article/view/251878", ACCESSED),
    ("kkaj_fusarium_fungicide_2564", "พัชรี บุญเรืองรอด, รัติยา พงศ์พิสุทธา, ชัยณรงค์ รัตนกรีฑากุล", "2564",
     "ปัจจัยทางสรีรวิทยาต่อการเจริญของ Fusarium solani สาเหตุโรคกิ่งแห้งกับทุเรียนและสารเคมีในการควบคุม (อ่านเฉพาะหน้าบทคัดย่อ)",
     "วารสารแก่นเกษตร 49(6): 1375-1387",
     "https://li01.tci-thaijo.org/index.php/agkasetkaj/article/view/249549", ACCESSED),
    ("doa_psd_france_2569", "กลุ่มพัฒนาระบบความปลอดภัยสินค้าพืช กองพัฒนาระบบและรับรองมาตรฐานสินค้าพืช กรมวิชาการเกษตร", "2569",
     "เอกสารประชาสัมพันธ์ เรื่อง มาตรการของฝรั่งเศส: การระงับการนำเข้าและจำหน่ายสินค้าอาหารที่ตรวจพบสารตกค้างของสารกำจัดศัตรูพืชบางชนิดที่ห้ามใช้ในสหภาพยุโรป (เบโนมิล คาร์เบนดาซิม ไธโอฟาเนต-เมทิล กลูโฟซิเนต แมนโคเซบ)",
     "กรมวิชาการเกษตร",
     "https://www.doa.go.th/psco/wp-content/uploads/2026/02/เอกสารแนบ-ประชาสัมพันธ์-เรื่อง-มาตรการตาม.pdf", ACCESSED),
    ("doa_fruit_insects_2557", "กลุ่มบริหารศัตรูพืช สำนักวิจัยพัฒนาการอารักขาพืช กรมวิชาการเกษตร", "2557",
     "เอกสารวิชาการ แมลงศัตรูไม้ผล (ISBN 978-974-436-767-9) บทแมลงศัตรูทุเรียน หน้า 1-23",
     "กรมวิชาการเกษตร กระทรวงเกษตรและสหกรณ์",
     "https://doa.go.th/share/attachment.php?aid=1208", "2026-12-09"),
    ("doa_oard6_rootrot_2565", "คณะทำงานจัดการความรู้ สำนักวิจัยและพัฒนาการเกษตรเขตที่ 6 กรมวิชาการเกษตร", "2565",
     "เทคโนโลยีผสมผสานการป้องกันกำจัดโรครากเน่าโคนเน่าทุเรียน ภาคตะวันออก (หน้า 7-9 สรุปคำแนะนำ GAP ทุเรียนของกรมวิชาการเกษตร 2546 และคำแนะนำตามระดับความรุนแรงของโรค ปี 2560 ของศูนย์วิจัยพืชสวนจันทบุรีและสำนักวิจัยพัฒนาการอารักขาพืช)",
     "กรมวิชาการเกษตร (ไฟล์เดียวกันมีที่ https://www.doa.go.th/oard6/wp-content/uploads/2022/09/เทคโนโลยีผสมผสานป้องกันโรครากเน่าทุเรียน.pdf)",
     "https://doa.go.th/share/attachment.php?aid=3063", "2026-12-09"),
    # ---- added round 5 (2026-12-09): life cycle, disease rules, tank mix, registration, images
    ("doa_ard_reg_db_2569", "กองควบคุมพืชและวัสดุการเกษตร กรมวิชาการเกษตร", "2569",
     "ฐานข้อมูลการขึ้นทะเบียนวัตถุอันตรายทางการเกษตร ปี พ.ศ. 2554 - ปัจจุบัน (ไฟล์ PDF สร้าง 16 ก.ค. 2569 รายการล่าสุดออก 2 ก.ค. 2569; ตรวจโดย ya ดู registered_products_README.md)",
     "กรมวิชาการเกษตร (หน้าเผยแพร่ https://www.doa.go.th/ard/?page_id=386)",
     "https://www.doa.go.th/ard/wp-content/uploads/2026/07/ฐานข้อมูล-ทะเบียนวัตถุอันตรายทางการเกษตร-ลงเว็ป-กคว.pdf", "2026-12-09"),
    ("pertanika_psyllid_1987", "Saet Gadug; Mohd Yusof Hussein", "1987",
     "The biology of the durian carsidarid, Tenaphalara malayensis Crawf. (Homoptera: Carsidaridae) (อ่านเฉพาะบทคัดย่อ)",
     "Pertanika 10(2): 243-246 (บันทึกใน FAO AGRIS)",
     "https://agris.fao.org/search/en/records/647750fef2e6fe92b3648562", "2026-12-09"),
    ("francis_pminor_2012", "Antonio W. Francis; Moses T. K. Kairo; Amy L. Roda", "2012",
     "Developmental and reproductive biology of Planococcus minor (Hemiptera: Pseudococcidae) under constant temperatures",
     "Florida Entomologist 95(2): 297-303",
     "https://doi.org/10.1653/024.095.0209 (ฉบับเต็ม https://journals.flvc.org/flaent/article/view/79286)", "2026-12-09"),
    ("frac_banana_wg_2022", "FRAC Banana Working Group", "2022",
     "Minutes of the 2022 Banana Working Group meeting and use recommendations for black Sigatoka (หัวข้อ 2.2 หน้า 8-11)",
     "FRAC / CropLife International",
     "https://www.frac.info/media/dcmejg1p/banana-wg-meeting-minutes-2022-english.pdf", "2026-12-09"),
    ("croplife_au_banana_2026", "CropLife Australia", "2026",
     "2026 Fungicide Resistance Management Strategy: Banana - Yellow Sigatoka (มีผล ณ 22 กรกฎาคม 2026)",
     "CropLife Australia",
     "https://media.croplife.org.au/2026/07/2026-FungicideRMS_Banana-Yellow-Sigatoka.pdf", "2026-12-09"),
    ("frac_pa_rec_2020", "FRAC Phenylamides Expert Forum", "2020",
     "Recommendations for Phenylamides (General Use Recommendations ปรับปรุงมีนาคม 2020)",
     "FRAC",
     "https://www.frac.info/frac-teams/expert-fora/phenylamides/recommendations-for-phenylamides", "2026-12-09"),
    ("unr_hortoil_2013", "Skelly, J.", "2013",
     "Horticultural Oils - What a Gardener Needs to Know (FS-13-20)",
     "University of Nevada, Reno Extension",
     "https://extension.unr.edu/publication.aspx?PubID=3029", "2026-12-09"),
    ("ucipm_citrus_oil_2017", "UC Statewide IPM Program", "2017",
     "Precautions for Using Petroleum Oil Sprays (UC IPM Citrus Pest Management Guidelines, UC ANR Publication 3441, text updated 02/17)",
     "University of California Agriculture and Natural Resources",
     "https://ipm.ucanr.edu/agriculture/citrus/precautions-for-using-petroleum-oil-sprays/", "2026-12-09"),
    ("cornell_copper_2020", "McGrath, M. T.", "2020",
     "Copper Fungicides for Organic and Conventional Disease Management in Vegetables (updated August 2020)",
     "Cornell University, Cornell Vegetables",
     "https://vegetables.cornell.edu/pest-management/disease-factsheets/copper-fungicides-for-organic-disease-management-in-vegetables", "2026-12-09"),
    ("vt_tankmix_2024", "Ling, E.; Parson, R.; Frank, D.; Mohamed, D.; Kline, K.; Horn, D.", "2024",
     "Understanding Spray Tank Mixing Practices (BSE-351P)",
     "Virginia Cooperative Extension, Virginia Tech",
     "https://pubs.ext.vt.edu/BSE/bse-351/bse-351.html", "2026-12-09"),
    ("inat_obs_181273775", "dhfischer (ผู้ใช้ iNaturalist)", "2026",
     "iNaturalist observation 181273775, photo id 315902757: Mudaria luteileprosa ตัวเต็มวัย ที่ Fraser's Hill มาเลเซีย (research grade; สัญญาอนุญาต CC BY 4.0; ปีคือปีที่เปิดอ่าน ไม่ใช่ปีที่ถ่าย)",
     "iNaturalist",
     "https://www.inaturalist.org/observations/181273775", "2026-12-09"),
    # ---- added 2026-12-11 (spray_intervals.csv round 2)
    ("nkpt_ext_mango_2565", "กลุ่มอารักขาพืช สำนักงานเกษตรจังหวัดนครปฐม (เรียบเรียงจากข้อมูลกรมวิชาการเกษตร)", "2565",
     "เอกสารเตือนภัย 4 หน้า: ระวังโรคแอนแทรคโนสในมะม่วง, ระวังโรคราแป้งในมะม่วง, แมลงวันหนอนชอนใบในพืชตระกูลแตง, ราสนิมขาวในผักบุ้งจีน "
     "(ไม่มีปีบนเอกสาร ปี 2565 มาจากวันที่สร้างไฟล์ PDF 28 ธ.ค. 2565)",
     "สำนักงานเกษตรและสหกรณ์จังหวัด (opsmoac.go.th) กระทรวงเกษตรและสหกรณ์",
     "https://www.opsmoac.go.th/nakhonpathom-warning-files-442991791434", "2026-12-11"),
    # ---- added 2026-12-11 (owner "ใช่ทั้งหมด" Q36-Q43, docs/research/interval-gaps-research.md)
    # only sources whose values were imported; accessed 2026-12-11
    ("vn_ppd_tbkt_2021", "Nguyễn Văn Liêm, Lê Đình Thao, Lê Thu Hiền และคณะ (Cục Bảo vệ thực vật)", "2021",
     "Quy trình quản lý tổng hợp bệnh héo ngọn, chết cây và một số sinh vật gây hại chính trên cây sầu riêng tại tỉnh Đắk Lắk (TBKT 01-114:2021/BVTV)",
     "Cục Bảo vệ thực vật, Bộ NN&PTNT (กรมอารักขาพืช เวียดนาม)",
     "https://ppd.gov.vn/FileUpload/Documents/P.%20Ke%20hoach/TBKT/21.12.25_%20Quy%20tr%C3%ACnh%20QLSB%20sau%20rieng-revised%203.pdf", "2026-12-11"),
    ("doa_ew_rayong_2569a", "คณะทำงานพยากรณ์และเตือนภัยศัตรูพืช กรมวิชาการเกษตร", "2569",
     "เตือนภัยการเกษตร ช่วงวันที่ 29 เมษายน - 12 พฤษภาคม 2569",
     "สำนักงานเกษตรและสหกรณ์จังหวัดระยอง (opsmoac.go.th)",
     "https://www.opsmoac.go.th/rayong-warning-files-481191791083", "2026-12-11"),
    ("doa_ew_chonburi_2569", "คณะทำงานพยากรณ์และเตือนภัยศัตรูพืช กรมวิชาการเกษตร", "2569",
     "เตือนภัยการเกษตร ช่วงวันที่ 10-23 มิถุนายน 2569",
     "สำนักงานเกษตรและสหกรณ์จังหวัดชลบุรี (opsmoac.go.th)",
     "https://www.opsmoac.go.th/chonburi-warning-files-481391791915", "2026-12-11"),
    ("pest_situation_2568_11", "ไม่ระบุผู้จัดทำในไฟล์", "2568",
     "สถานการณ์ศัตรูพืชระบาด ข้อมูล ณ วันที่ 12 พฤศจิกายน 2568",
     "สำนักงานเกษตรและสหกรณ์จังหวัดสระแก้ว (opsmoac.go.th)",
     "https://www.opsmoac.go.th/sakaeo-warning-files-472891791195", "2026-12-11"),
    ("ir4_algal_2019", "Vea, E.; Palmer, C. (IR-4 Environmental Horticulture Program)", "2019",
     "Algal Leaf Spot Efficacy & Literature Review: Cephaleuros virescens",
     "IR-4 Project, NC State University",
     "https://ir4.cals.ncsu.edu/ehc/RegSupport/ResearchSummary/AlgalLeafSpotEfficacySummary2019.pdf", "2026-12-11"),
    ("ufifas_pp344_2018", "Phillips, D.; Flor, N. C.; Harmon, P. F.", "2018",
     "Algal Stem Blotch in Southern Highbush Blueberry in Florida (PP344)",
     "UF/IFAS Extension EDIS",
     "https://doi.org/10.32473/edis-pp344-2018", "2026-12-11"),
    ("reuveni2018_cropprot", "Reuveni, M.; Gur, L.; Farber, A.", "2018",
     "Development of improved disease management for powdery mildew on mango trees in Israel (อ่านเฉพาะบทคัดย่อ)",
     "Crop Protection (Elsevier)",
     "https://doi.org/10.1016/j.cropro.2017.07.017 (บทคัดย่อ https://agris.fao.org/search/en/records/65e00f594c5aef494fe7d8d4)", "2026-12-11"),
    ("perez2017_pab", "Pérez-Rodríguez, A.; Monteón-Ojeda, A.; Mora-Aguilera, J. A.; Hernández-Castro, E.", "2017",
     "Epidemiology and strategies for chemical management of powdery mildew in mango",
     "Pesquisa Agropecuária Brasileira 52(9): 715-723",
     "https://doi.org/10.1590/S0100-204X2017000900003", "2026-12-11"),
    ("chomchaj1999_ppc", "Amnat Chomchajchawarn; Kittiphum Guywipakbanyai; Singhadej Techanaparuks; Veerayut Jirapanich; Sayomchai Singhara Na Ayuthaya", "1999",
     "Evaluation of fenazaquin 20 percent SC for the control of African red mite, Eutetranychus africanus (Tucker) in durian (อ่านเฉพาะบทคัดย่อ)",
     "Proceedings of the Fourth National Plant Protection Conference, Thailand Plant Protection Association หน้า 9-12",
     "https://agris.fao.org/search/es/records/6472456753aa8c8963043947", "2026-12-11"),
    ("ctahr_ckm_adestructor_2007", "Kessing, J. L. M.; Mau, R. F. L. (ปรับปรุงโดย Diez, J. M.)", "2007",
     "Aspidiotus destructor (Crop Knowledge Master)",
     "University of Hawaii CTAHR",
     "https://cms.ctahr.hawaii.edu/ckm/Home/Insects-and-Other-Pests/Scales/Aspidiotus-destructor", "2026-12-11"),
    ("salahuddin2015_pjz", "Salahuddin; Rahman, H.; Khan, I.; Daud, M. K.; Mamoon-ur-Rashid, M.", "2015",
     "Biology of coconut scale, Aspidiotus destructor, on mango under laboratory and greenhouse conditions (อ่านเฉพาะบทคัดย่อ)",
     "Pakistan Journal of Zoology 47(4): 1163-1170",
     "ecc.isc.ac/showJournal/9277/82241/1080286 (บทคัดย่อ)", "2026-12-11"),
    ("kersting1999_jae", "Kersting, U.; Satar, S.; Uygun, N.", "1999",
     "Effect of temperature on development rate and fecundity of apterous Aphis gossypii reared on Gossypium hirsutum (อ่านเฉพาะบทคัดย่อ)",
     "Journal of Applied Entomology 123(1): 23-27",
     "https://doi.org/10.1046/j.1439-0418.1999.00309.x", "2026-12-11"),
    ("kimura1978_jarq", "Kimura, N.", "1978",
     "A new nettle caterpillar of oil palm in Sabah, Malaysia",
     "JARQ 12(1): 53-54",
     "https://www.jircas.go.jp/sites/default/files/publication/jarq/12-1-053-054_0.pdf", "2026-12-11"),
    ("redmanking_homona", "Redman King, C. B.", "ไม่ทราบปี (ราว 1934-35)",
     "The Tea Tortrix (Homona coffearia Nietn.)",
     "NSF Sri Lanka Digital Library",
     "https://dl.nsf.gov.lk/bitstreams/636380ed-0d35-49ab-ba6e-812abcdd6bea/download", "2026-12-11"),
    ("minamikawa1953_tea", "Minamikawa, J.", "1953",
     "Biological Notes on the Tea Small Tortrix (Adoxophyes privatana) Part 2 (อ่านเฉพาะบทคัดย่อ)",
     "Tea Research Journal 1953(2): 36-41",
     "https://doi.org/10.5979/cha.1953.2_36", "2026-12-11"),
    ("naturalis_tortricidae_aprivatana", "Naturalis Biodiversity Center", "ไม่ระบุ",
     "Eurasian Tortricidae database: Adoxophyes privatana (species id 115547, อ้าง Siu-King 1958)",
     "Naturalis Biodiversity Center",
     "Eurasian Tortricidae database species id 115547", "2026-12-11"),
    ("zhong2017_fe", "Zhong, B.; Lv, C.; Qin, W.", "2017",
     "Effect of temperature on the population growth of Tirathaba rufivena on Areca catechu",
     "Florida Entomologist 100(3): 578-582",
     "https://doi.org/10.1653/024.100.0314", "2026-12-11"),
    ("su2019_tmundella", "Su, C. M. และคณะ", "2019",
     "Life cycle of oil palm bunch moth, Tirathaba mundella, on artificial diet (อ่านเฉพาะบทคัดย่อ)",
     "Universiti Putra Malaysia (ระเบียน PSAS IR)",
     "http://psasir.upm.edu.my/id/eprint/81222/", "2026-12-11"),
    ("mir2018_jer", "Mir, A. H.", "2018",
     "Bionomics of Batocera rufomaculata in mulberry farms of Jammu and Kashmir (อ่านเฉพาะบทคัดย่อ)",
     "Journal of Entomological Research 42(2): 245-254",
     "https://doi.org/10.5958/0974-4576.2018.00041.5", "2026-12-11"),
    ("ppdb_2026", "University of Hertfordshire AERU", "2026",
     "PPDB: Pesticide Properties DataBase (รายงานรายสาร เลขหน้ารายงานอยู่ใน notes ของ active_ingredients.csv)",
     "University of Hertfordshire",
     "https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/", "2026-12-11"),
    ("bpdb_2026", "University of Hertfordshire AERU", "2026",
     "BPDB: Bio-Pesticides DataBase (รายงานรายสายพันธุ์)",
     "University of Hertfordshire",
     "https://sitem.herts.ac.uk/aeru/bpdb/Reports/", "2026-12-11"),
    ("epa_eco_effects", "US EPA", "ไม่ระบุ",
     "Technical Overview of Ecological Risk Assessment: Ecological Effects Characterization (เกณฑ์ contact LD50 ของผึ้ง)",
     "US EPA",
     "https://www.epa.gov/pesticide-science-and-assessing-pesticide-risks/technical-overview-ecological-risk-assessment-0", "2026-12-11"),
    ("ncda_label_pollinator", "NCDA&CS", "ไม่ระบุ",
     "Protecting Pollinators through the Pesticide Label",
     "North Carolina Department of Agriculture & Consumer Services",
     "https://ncagr.gov/divisions/structural-pest-control-and-pesticides/pollinator/protecting-pollinators-through-the-pesticide-label-pdf/open", "2026-12-11"),
    ("ncda_traffic_light", "NCDA&CS Structural Pest Control and Pesticides Division", "ไม่ระบุ",
     "Pesticide Toxicity to Bees \"Traffic Light\"",
     "North Carolina Department of Agriculture & Consumer Services",
     "https://ncagr.gov/divisions/structural-pest-control-and-pesticides/pesticide/pollinator/traffic-light-pesticide-toxicity-to-bees-pdf/open", "2026-12-11"),
    ("epa_rt25", "US EPA", "ไม่ระบุ",
     "Residual Time to 25% Bee Mortality (RT25) Data",
     "US EPA",
     "https://epa.gov/pollinator-protection/residual-time-25-bee-mortality-rt25-data", "2026-12-11"),
    ("epa_sulfur_red_1991", "US EPA", "1991",
     "R.E.D. Facts: Sulfur (EPA 738-F-91-110)",
     "US EPA",
     "https://archive.epa.gov/pesticides/reregistration/web/pdf/0031fact.pdf", "2026-12-11"),
    ("epa_copper_red_2006", "US EPA", "2006",
     "Reregistration Eligibility Decision for Coppers (EPA 738-R-06-020)",
     "US EPA",
     "https://archive.epa.gov/pesticides/reregistration/web/pdf/copper_red.pdf", "2026-12-11"),
    ("epa_copper_facts_2008", "US EPA", "2008",
     "Copper Facts (EPA 738-F-06-014)",
     "US EPA",
     "https://archive.epa.gov/pesticides/reregistration/web/pdf/copper_red_fs.pdf", "2026-12-11"),
    ("epa_trichoderma_2007", "US EPA", "2007",
     "Trichoderma Species Summary Document, Registration Review",
     "US EPA",
     "https://archive.epa.gov/oppsrrd1/registration_review/web/pdf/trichoderma_summary.pdf", "2026-12-11"),
    ("npic_fipronil_2009", "Jackson, D.; Cornell, C. B.; Luukinen, B.; Buhl, K.; Stone, D.", "2009",
     "Fipronil Technical Fact Sheet",
     "National Pesticide Information Center, Oregon State University",
     "https://www.npic.orst.edu/factsheets/archive/fiptech.html", "2026-12-11"),
    ("doa_ard_banned_list", "กลุ่มควบคุมวัตถุอันตราย สำนักควบคุมพืชและวัสดุการเกษตร กรมวิชาการเกษตร", "ไม่ระบุ (รายการล่าสุดในไฟล์คือประกาศฉบับที่ 6 พ.ศ. 2563)",
     "วัตถุอันตรายทางการเกษตรที่ได้ประกาศห้ามใช้แล้ว (ตารางที่ 1-8 ปี 2520 ถึงฉบับที่ 6 พ.ศ. 2563)",
     "กรมวิชาการเกษตร (สำเนาบนเว็บไซต์ ส.ป.ก. alro.go.th)",
     "https://alro.go.th/uploads/org/public/files/วัตถุอันตรายทางการเกษตรที่ได้ประกาศเป็นวัตถุอันตรายชนิดที่-4-1.pdf", "2026-12-11"),
]
A57 = "doa_fruit_insects_2557"
O6 = "doa_oard6_rootrot_2565"
O6NOTE = "สวพ.6 (2565) อ้างต่อจาก"  # secondary-citation prefix
IRAC = "irac_moa_v11_5_2026"
FRAC = "frac_code_list_2026"
H56 = "moi_haz_list_2556"
H63 = "moi_haz_list6_2563"
H68 = "moi_haz_list8_2568"
HIX = "doa_ard_haz_index"
K63 = "kkaj_fusarium_dieback_2563"
K64 = "kkaj_fusarium_fungicide_2564"
FR69 = "doa_psd_france_2569"

# ---------------------------------------------------------------- MoA groups
SUBNOTE = ("IRAC v11.5 ข้อ 7.4: โอกาสดื้อข้ามระหว่างกลุ่มย่อยในกลุ่มหลักเดียวกันสูงกว่าระหว่างกลุ่มหลัก "
           "จึงควรหลีกเลี่ยงการหมุนเวียนระหว่างกลุ่มย่อย ให้นับการพ่นซ้ำตามรหัสกลุ่มหลัก")
NORISK = "IRAC ไม่ได้กำหนดระดับความเสี่ยงรายกลุ่มในตารางนี้"
MOA = [
    ("IRAC", "1", "Acetylcholinesterase (AChE) inhibitors ยับยั้งเอนไซม์อะเซทิลโคลีนเอสเทอเรส ออกฤทธิ์ต่อระบบประสาท กลุ่มย่อย 1A Carbamates และ 1B Organophosphates", NORISK,
     SUBNOTE + " (1A กับ 1B มีตำแหน่งออกฤทธิ์เดียวกัน)", "2026", IRAC),
    ("IRAC", "2", "GABA-gated chloride channel blockers ปิดกั้นช่องคลอไรด์ที่ควบคุมด้วย GABA ออกฤทธิ์ต่อระบบประสาท กลุ่มย่อย 2A Cyclodiene organochlorines และ 2B Phenylpyrazoles (Fiproles)", NORISK,
     SUBNOTE, "2026", IRAC),
    ("IRAC", "3", "Sodium channel modulators รบกวนช่องโซเดียม ออกฤทธิ์ต่อระบบประสาท กลุ่มย่อย 3A Pyrethroids, Pyrethrins และ 3B DDT, Methoxychlor", NORISK,
     "สารไพรีทรอยด์ทุกตัวอยู่กลุ่มย่อย 3A เดียวกัน การสลับระหว่างแลมบ์ดา-ไซฮาโลทริน เดลทาเมทริน เบตา-ไซฟลูทริน ไม่ถือเป็นการหมุนเวียนกลุ่ม; " + SUBNOTE, "2026", IRAC),
    ("IRAC", "4", "Nicotinic acetylcholine receptor (nAChR) competitive modulators จับตัวรับนิโคตินิกอะเซทิลโคลีน ออกฤทธิ์ต่อระบบประสาท กลุ่มย่อย 4A Neonicotinoids ถึง 4F", NORISK,
     "IRAC v11.5 ข้อ 7.4: กลุ่มย่อย 4A-4F เชื่อว่ามีตำแหน่งออกฤทธิ์เดียวกัน แต่หลักฐานปัจจุบันชี้ว่าความเสี่ยงการดื้อข้ามแบบเมแทบอลิกระหว่างกลุ่มย่อยต่ำ; สารนีโอนิโคตินอยด์ทุกตัวในฐานข้อมูลนี้อยู่กลุ่มย่อย 4A เดียวกัน การสลับกันเองไม่ถือเป็นการหมุนเวียนกลุ่ม", "2026", IRAC),
    ("IRAC", "9", "Chordotonal organ TRPV channel modulators รบกวนช่อง TRPV ของอวัยวะคอร์โดโทนัล ออกฤทธิ์ต่อระบบประสาท กลุ่มย่อย 9B Pyridine azomethine derivatives และ 9D", NORISK,
     SUBNOTE, "2026", IRAC),
    ("IRAC", "10", "Mite growth inhibitors affecting CHS1 ยับยั้งการเจริญเติบโตของไร กลุ่มย่อย 10A Clofentezine, Diflovidazin, Hexythiazox และ 10B Etoxazole", NORISK,
     "IRAC v11.5 ข้อ 7.4: เฮกซีไทอะซอกซ์ถูกจัดร่วมกับโคลเฟนเทซีนเพราะพบการดื้อข้ามกัน; " + SUBNOTE, "2026", IRAC),
    ("IRAC", "12", "Inhibitors of mitochondrial ATP synthase ยับยั้งการสังเคราะห์ ATP ในไมโทคอนเดรีย กลุ่มย่อย 12A Diafenthiuron, 12B Organotin miticides, 12C Propargite, 12D Tetradifon", NORISK,
     SUBNOTE, "2026", IRAC),
    ("IRAC", "16", "Inhibitors of chitin biosynthesis, type 1 ยับยั้งการสังเคราะห์ไคติน แบบที่ 1 (Buprofezin) ควบคุมการเจริญเติบโต", NORISK,
     "", "2026", IRAC),
    ("IRAC", "19", "Octopamine receptor agonists กระตุ้นตัวรับออกโทพามีน (Amitraz) ออกฤทธิ์ต่อระบบประสาท", NORISK,
     "", "2026", IRAC),
    ("IRAC", "29", "Chordotonal organ nicotinamidase inhibitors ยับยั้งนิโคตินามิเดสของอวัยวะคอร์โดโทนัล (Flonicamid) ออกฤทธิ์ต่อระบบประสาท", NORISK,
     "", "2026", IRAC),
    ("IRAC", "UNM", "Non-specific mechanical and physical disruptors สารที่ออกฤทธิ์ทางกายภาพแบบไม่จำเพาะ (Mineral oil, Diatomaceous earth) กลไกเป้าหมายไม่ทราบแน่ชัด", NORISK,
     "", "2026", IRAC),
    ("FRAC", "1", "MBC fungicides (Methyl Benzimidazole Carbamates) เป้าหมาย B1 tubulin polymerization รบกวนการแบ่งเซลล์", "สูง (High Risk)",
     "ดื้อข้ามกันในทุกสารของกลุ่ม (เบโนมิล คาร์เบนดาซิม ไทอะเบนดาโซล ไธโอฟาเนต-เมทิล) และดื้อข้ามเชิงลบกับ N-phenyl carbamates", "2026", FRAC),
    ("FRAC", "3", "DMI fungicides (DeMethylation Inhibitors, SBI Class I) ยับยั้งการสังเคราะห์สเตอรอล ยีนเป้าหมาย cyp51 (erg11)", "ปานกลาง (Medium Risk)",
     "FRAC ระบุว่าควรถือว่ามีการดื้อข้ามระหว่างสาร DMI ที่ออกฤทธิ์ต่อเชื้อราชนิดเดียวกัน แต่ไม่ดื้อข้ามกับ SBI กลุ่มอื่น", "2026", FRAC),
    ("FRAC", "4", "PA fungicides (PhenylAmides) เป้าหมาย A1 RNA polymerase I รบกวนการสังเคราะห์กรดนิวคลีอิก", "สูง (High Risk)",
     "การดื้อและการดื้อข้ามเป็นที่ทราบกันดีในเชื้อโอโอไมซีตหลายชนิด; กรมวิชาการเกษตร (2562) ระบุว่าเสี่ยงสูงโดยเฉพาะเชื้อ Phytophthora", "2026", FRAC),
    ("FRAC", "6", "Phosphoro-thiolates และ Dithiolanes เป้าหมาย F2 phospholipid biosynthesis, methyltransferase", "ต่ำถึงปานกลาง (Low to Medium Risk)",
     "พบการดื้อในเชื้อราบางชนิด", "2026", FRAC),
    ("FRAC", "7", "SDHI (Succinate dehydrogenase inhibitors) ยับยั้งการหายใจที่ complex II", "ปานกลางถึงสูง (Medium to High Risk)",
     "พบการดื้อในเชื้อราหลายชนิดจากการกลายพันธุ์ของยีน sdh ต้องมีการจัดการการดื้อยา", "2026", FRAC),
    ("FRAC", "11", "QoI fungicides (Quinone outside Inhibitors) เป้าหมาย C3 complex III cytochrome bc1 ที่ตำแหน่ง Qo ยับยั้งการหายใจ", "สูง (High Risk)",
     "ดื้อข้ามกันในทุกสารของรหัส 11 สำหรับเชื้อกลายพันธุ์ G143A", "2026", FRAC),
    ("FRAC", "P 07", "Phosphonates (fosetyl-Al, phosphorous acid and salts) กลุ่ม P ชักนำระบบป้องกันตัวของพืช", "ต่ำ (Low Risk)",
     "มีรายงานการดื้อน้อยรายในเชื้อไม่กี่ชนิด; ย้ายจากรหัส U33 เป็น P 07 เมื่อปี 2018 (เอกสารกรมวิชาการเกษตร 2562 เขียนว่า P 07 (33))", "2026", FRAC),
    ("FRAC", "M 01", "Inorganic copper (เกลือทองแดงชนิดต่าง ๆ) กลุ่ม M ออกฤทธิ์หลายตำแหน่งแบบสัมผัส", "ต่ำ (กลุ่ม M ถือเป็นกลุ่มเสี่ยงต่ำ ไม่พบสัญญาณการดื้อ)",
     "", "2026", FRAC),
    ("FRAC", "M 02", "Inorganic sulphur กำมะถัน กลุ่ม M ออกฤทธิ์หลายตำแหน่งแบบสัมผัส", "ต่ำ (กลุ่ม M ถือเป็นกลุ่มเสี่ยงต่ำ ไม่พบสัญญาณการดื้อ)",
     "", "2026", FRAC),
    ("FRAC", "M 03", "Dithiocarbamates and relatives (mancozeb, propineb ฯลฯ) กลุ่ม M ออกฤทธิ์หลายตำแหน่งแบบสัมผัส", "ต่ำ (กลุ่ม M ถือเป็นกลุ่มเสี่ยงต่ำ ไม่พบสัญญาณการดื้อ)",
     "", "2026", FRAC),
    ("FRAC", "BM 02", "Biologicals with multiple modes of action: microbial จุลินทรีย์มีชีวิตหรือสารสกัด (Trichoderma spp., Bacillus spp. ฯลฯ) แข่งขัน เป็นปรสิต สร้างสารปฏิชีวนะ ชักนำภูมิต้านทานพืช", "ไม่ทราบการดื้อ (resistance not known)",
     "FRAC ระบุรายสายพันธุ์ สายพันธุ์ที่ใช้ในไทยอาจไม่ใช่สายพันธุ์ที่อยู่ในตาราง", "2026", FRAC),
]

# ---------------------------------------------------------------- active ingredients
BEE_DOA = "มีพิษร้ายแรงต่อผึ้ง (กรมวิชาการเกษตร 2566) หลีกเลี่ยงการพ่นช่วงดอกบาน"
BEE_MEM = MEM + " เป็นพิษสูงต่อผึ้งและแมลงผสมเกสร หลีกเลี่ยงการพ่นช่วงดอกบาน"
T3 = "บัญชี 1.1 ประกาศ พ.ศ. 2556 จัดเป็นวัตถุอันตรายชนิดที่ 3 (ลำดับที่ %s) ไม่พบการเปลี่ยนเป็นชนิดที่ 4 ในฉบับที่ 2-8"
GRP_I = "ไม่ปรากฏชื่อเฉพาะในบัญชี 1.1 จึงอยู่ใต้กลุ่มสารควบคุมบัญชี 1.2 ลำดับที่ 10 (สารป้องกันกำจัดแมลงหรือสัตว์ศัตรูพืช ชนิดที่ 2) ไม่พบในรายการชนิดที่ 4"
GRP_F = "ไม่ปรากฏชื่อเฉพาะในบัญชี 1.1 จึงอยู่ใต้กลุ่มสารควบคุมบัญชี 1.2 ลำดับที่ 11 (สารป้องกันกำจัดโรคพืช ชนิดที่ 2) ไม่พบในรายการชนิดที่ 4"
LEGAL = [H56, HIX, H68]
EXPORT = ("ระวังตลาดส่งออก: กรมวิชาการเกษตร (2569) แจ้งว่าฝรั่งเศสระงับสินค้าอาหารบางรายการที่ตรวจพบสารนี้ตั้งแต่ 8 ม.ค. 2569 "
          "และ Codex สมัยที่ 48 (ค.ศ. 2025) เพิกถอน MRL ของคาร์เบนดาซิมและสารที่สลายเป็นคาร์เบนดาซิม ให้ตรวจ MRL ของประเทศปลายทางก่อนใช้")

def ai(id_, en, th, typ, system, grp, sub, chem, status, prec, srcs, ver, notes):
    return (id_, en, th, typ, system, grp, sub, chem, status, prec, ";".join(srcs), ver, notes)

INS, ACA, FUN, BIO = "สารกำจัดแมลง", "สารกำจัดไร", "สารป้องกันกำจัดโรคพืช", "ชีวภัณฑ์"
OK, BAN, UNK = "ใช้ได้", "ห้ามใช้", "ยังไม่ได้ยืนยัน"
NOREG = "ไม่มีทะเบียนที่ใช้ได้"  # added round 5: not banned by law, but no unexpired product registration
REGDB = "doa_ard_reg_db_2569"
AIS = [
    ai("thiamethoxam", "thiamethoxam", "ไทอะมีทอกแซม", INS, "IRAC", "4", "4A", "Neonicotinoids", OK,
       INF + " อยู่กลุ่มย่อย 4A เดียวกับสารที่กรมวิชาการเกษตรระบุว่ามีพิษร้ายแรงต่อผึ้ง (เอกสารไม่ได้ระบุคำเตือนเฉพาะสารนี้ในตารางทุเรียน) ควรหลีกเลี่ยงช่วงดอกบาน",
       [IRAC, S66] + LEGAL, V, T3 % "153? ดูหมายเหตุ".replace("153? ดูหมายเหตุ", "ตามบัญชี")),
    ai("imidacloprid", "imidacloprid", "อิมิดาโคลพริด", INS, "IRAC", "4", "4A", "Neonicotinoids", OK,
       BEE_DOA + "; ระดับความเป็นพิษ WHO ปานกลาง (LD50 131) ตามเอกสารปี 2566", [IRAC, S66] + LEGAL, V, T3 % "ตามบัญชี"),
    ai("dinotefuran", "dinotefuran", "ไดโนทีฟูแรน", INS, "IRAC", "4", "4A", "Neonicotinoids", OK,
       BEE_DOA, [IRAC, S66] + LEGAL, V, GRP_I),
    ai("clothianidin", "clothianidin", "โคลไทอะนิดิน", INS, "IRAC", "4", "4A", "Neonicotinoids", OK,
       BEE_DOA, [IRAC, S66] + LEGAL, V, T3 % "117"),
    ai("acetamiprid", "acetamiprid", "อะซีทามิพริด", INS, "IRAC", "4", "4A", "Neonicotinoids", OK,
       "ความเป็นพิษต่อผึ้ง: รุนแรง (มีพิษร้ายแรงต่อผึ้ง ตามตารางคำแนะนำกรมวิชาการเกษตร 2566) ห้ามพ่นช่วงดอกบาน"
       "; ระดับความเป็นพิษ WHO ปานกลาง (LD50 146) ตามเอกสารปี 2566", [IRAC, S66] + LEGAL, V,
       T3 % "593" + " | เจ้าของโปรเจกต์ตัดสินใจ 9 ธ.ค. 2569 ให้ยึดระดับพิษต่อผึ้งตามกรมวิชาการเกษตร (รุนแรง) แม้ PPDB จัดระดับปานกลาง (ดู ai_properties.csv)"),
    ai("lambda_cyhalothrin", "lambda-cyhalothrin", "แลมบ์ดา-ไซฮาโลทริน", INS, "IRAC", "3", "3A", "Pyrethroids, Pyrethrins", OK,
       "ระดับความเป็นพิษ WHO ปานกลาง (LD50 56) ตามเอกสารปี 2566 ต้องสวมอุปกรณ์ป้องกันครบ; " + BEE_MEM, [IRAC, S66] + LEGAL, V, T3 % "553"),
    ai("deltamethrin", "deltamethrin", "เดลทาเมทริน", INS, "IRAC", "3", "3A", "Pyrethroids, Pyrethrins", OK,
       "ระดับความเป็นพิษ WHO ปานกลาง (LD50 87) ตามเอกสารปี 2566; " + BEE_MEM, [IRAC, S66] + LEGAL, V, T3 % "ตามบัญชี"),
    ai("beta_cyfluthrin", "beta-cyfluthrin", "เบตา-ไซฟลูทริน", INS, "IRAC", "3", "3A", "Pyrethroids, Pyrethrins", OK,
       BEE_MEM, [IRAC, I62] + LEGAL, V, T3 % "324"),
    ai("carbaryl", "carbaryl", "คาร์บาริล", INS, "IRAC", "1", "1A", "Carbamates", OK,
       "ระดับความเป็นพิษ WHO ปานกลาง (LD50 614) ตามเอกสารปี 2566; " + BEE_MEM, [IRAC, S66] + LEGAL, V, T3 % "ตามบัญชี"),
    ai("carbosulfan", "carbosulfan", "คาร์โบซัลแฟน", INS, "IRAC", "1", "1A", "Carbamates", NOREG,
       "ไม่มีผลิตภัณฑ์ที่มีทะเบียนใช้ได้ในไทย ห้ามแนะนำ; " + BEE_MEM, [IRAC, I62, REGDB] + LEGAL, V,
       T3 % "99" + " ไม่ได้ถูกห้ามตามบัญชีวัตถุอันตราย แต่ฐานข้อมูลทะเบียนกรมวิชาการเกษตร (ตรวจ 9 ธ.ค. 2569) พบ 182 รายการ ทะเบียนปี 2555-2560 หมดอายุทั้งหมด ล่าสุด 19 ก.ค. 2566 "
       "จึงถอดออกจาก recommendations.csv ตามที่เจ้าของตัดสินใจ (เอกสาร 2562 และ สวพ.8 เคยแนะนำสำหรับเพลี้ยไก่แจ้ หนอนเจาะผล เพลี้ยไฟพริก) เอกสารปี 2566 ไม่มีสารนี้ในตารางทุเรียน"),
    ai("diazinon", "diazinon", "ไดอะซินอน", INS, "IRAC", "1", "1B", "Organophosphates", OK,
       "ระดับความเป็นพิษ WHO ปานกลาง (LD50 1,139) ตามเอกสารปี 2566; " + BEE_MEM, [IRAC, S66] + LEGAL, V, T3 % "ตามบัญชี"),
    ai("malathion", "malathion", "มาลาไทออน", INS, "IRAC", "1", "1B", "Organophosphates", OK,
       BEE_MEM, [IRAC, I62] + LEGAL, V, T3 % "ตามบัญชี"),
    ai("chlorpyrifos", "chlorpyrifos", "คลอร์ไพริฟอส", INS, "IRAC", "1", "1B", "Organophosphates", BAN,
       "ห้ามผลิต นำเข้า ส่งออก และมีไว้ในครอบครอง ห้ามใช้ทุกกรณี",
       [IRAC, H63, HIX], V,
       "วัตถุอันตรายชนิดที่ 4 ตามประกาศฉบับที่ 6 พ.ศ. 2563 มีผล 1 มิ.ย. 2563 (รวมคลอร์ไพริฟอส-เมทิล) เอกสารกรมวิชาการเกษตรปี 2562 และเอกสาร สวพ.8 ยังมีคำแนะนำสารนี้สำหรับเพลี้ยแป้ง เพลี้ยหอยเกล็ด มอดเจาะลำต้น ด้วงหนวดยาว หนอนเจาะผล ซึ่งใช้ไม่ได้แล้ว จึงไม่ใส่ในตารางคำแนะนำ"),
    ai("fipronil", "fipronil", "ฟิโพรนิล", INS, "IRAC", "2", "2B", "Phenylpyrazoles (Fiproles)", OK,
       "ระดับความเป็นพิษ WHO ปานกลาง (LD50 92) ตามเอกสารปี 2566; " + BEE_MEM, [IRAC, S66] + LEGAL, V, T3 % "447"),
    ai("flonicamid", "flonicamid", "ฟลอนิคามิด", INS, "IRAC", "29", "", "Flonicamid", OK,
       "", [IRAC, S66] + LEGAL, V, GRP_I),
    ai("buprofezin", "buprofezin", "บูโพรเฟซิน", INS, "IRAC", "16", "", "Buprofezin", OK,
       "ระดับความเป็นพิษ WHO น้อย ตามเอกสารปี 2566", [IRAC, S66] + LEGAL, V, T3 % "321"),
    ai("pymetrozine", "pymetrozine", "ไพมีโทรซีน", INS, "IRAC", "9", "9B", "Pyridine azomethine derivatives", OK,
       "", [IRAC, S66] + LEGAL, V, GRP_I),
    ai("petroleum_oil", "mineral oil (white oil, refined petroleum oil)", "ไวต์ออยล์ หรือ รีไฟน์ปิโตรเลียมออยล์", INS, "IRAC", "UNM", "", "Mineral oil", OK,
       MEM + " เสี่ยงทำให้ใบและผลอ่อนไหม้เมื่อพ่นช่วงแดดจัด และไม่ควรใช้ร่วมหรือใกล้กับกำมะถัน",
       [IRAC, I62] + LEGAL, V,
       "เอกสารกรมวิชาการเกษตรเรียกว่า white oil; IRAC จัด Mineral oil ไว้กลุ่ม UNM " + INF + " ถือว่า white oil คือ mineral oil ตามชื่อในบัญชีวัตถุอันตราย (ไวต์ออยล์ หรือ รีไฟน์ปิโตรเลียมออยล์ มีเงื่อนไขตามช่วงการกลั่น แก้ไขโดยฉบับที่ 2 พ.ศ. 2558)"),
    ai("propargite", "propargite", "โพรพาร์ไกต์", ACA, "IRAC", "12", "12C", "Propargite", OK,
       "ระดับความเป็นพิษ WHO น้อย (LD50 2,639) ตามเอกสารปี 2566", [IRAC, S66] + LEGAL, V, T3 % "387"),
    ai("amitraz", "amitraz", "อะมิทราซ", ACA, "IRAC", "19", "", "Amitraz", OK,
       "ระดับความเป็นพิษ WHO ปานกลาง (LD50 800) ตามเอกสารปี 2566", [IRAC, S66] + LEGAL, V, T3 % "ตามบัญชี"),
    ai("hexythiazox", "hexythiazox", "เฮกซีไทอะซอกซ์", ACA, "IRAC", "10", "10A", "Clofentezine, Diflovidazin, Hexythiazox", OK,
       "ไม่มีพิษเฉียบพลันตามเกณฑ์ WHO (LD50 >5,000) ตามเอกสารปี 2566", [IRAC, S66] + LEGAL, V, T3 % "683"),
    ai("metalaxyl", "metalaxyl", "เมทาแลกซิล", FUN, "FRAC", "4", "", "PA-fungicides (PhenylAmides): acylalanines", OK,
       "กลุ่มเสี่ยงดื้อสูง กรมวิชาการเกษตร (2562) เตือนว่าไม่ควรพ่นหรือราดป้องกันต้นปกติเป็นประจำ และไม่ควรผสมสารรหัส FRAC เดียวกัน",
       [FRAC, D62] + LEGAL, V, T3 % "522"),
    ai("fosetyl_aluminium", "fosetyl-aluminium (fosetyl-Al)", "ฟอสอีทิล-อะลูมิเนียม", FUN, "FRAC", "P 07", "", "Phosphonates: ethyl phosphonates", OK,
       "", [FRAC, D62] + LEGAL, V, T3 % "445"),
    ai("phosphonic_acid", "phosphonic acid (phosphorous acid and salts)", "ฟอสโฟนิก แอซิด (กรดฟอสโฟนิก)", FUN, "FRAC", "P 07", "", "Phosphonates: phosphorous acid and salts", OK,
       "กรมวิชาการเกษตร (2562) แนะนำสำหรับฉีดเข้าลำต้นและราดดิน ระวังไม่ให้น้ำยาไหลซึมออกนอกรูเจาะ",
       [FRAC, D62] + LEGAL, V, T3 % "ตามบัญชี" + " FRAC ใช้ชื่อ phosphorous acid and salts เอกสารกรมวิชาการเกษตรใช้ทั้ง phosphonic acid และ phosphorous acid"),
    ai("copper_oxychloride", "copper oxychloride", "คอปเปอร์ออกซีคลอไรด์", FUN, "FRAC", "M 01", "", "Inorganic: copper (different salts)", OK,
       MEM + " สารประกอบทองแดงอาจทำให้ใบอ่อน ดอก และผลอ่อนไหม้ โดยเฉพาะเมื่ออากาศชื้นหรือน้ำผสมเป็นกรด",
       [FRAC, D62] + LEGAL, V, T3 % "ตามบัญชี"),
    ai("copper_hydroxide", "copper hydroxide", "คอปเปอร์ไฮดรอกไซด์", FUN, "FRAC", "M 01", "", "Inorganic: copper (different salts)", OK,
       MEM + " สารประกอบทองแดงอาจทำให้ใบอ่อน ดอก และผลอ่อนไหม้ โดยเฉพาะเมื่ออากาศชื้นหรือน้ำผสมเป็นกรด",
       [FRAC, D62] + LEGAL, V, T3 % "ตามบัญชี" + " (บัญชีใช้ชื่อ คอปเปอร์ (II) ไฮดรอกไซด์)"),
    ai("cuprous_oxide", "cuprous oxide", "คิวปรัสออกไซด์", FUN, "FRAC", "M 01", "", "Inorganic: copper (different salts)", OK,
       MEM + " สารประกอบทองแดงอาจทำให้ใบอ่อน ดอก และผลอ่อนไหม้ โดยเฉพาะเมื่ออากาศชื้นหรือน้ำผสมเป็นกรด",
       [FRAC, D62] + LEGAL, V, T3 % "ตามบัญชี"),
    ai("sulfur", "sulphur (sulfur)", "ซัลเฟอร์ หรือกำมะถัน", FUN, "FRAC", "M 02", "", "Inorganic: sulphur", OK,
       MEM + " เสี่ยงทำให้ใบไหม้เมื่ออากาศร้อนจัด และไม่ควรใช้ร่วมหรือใกล้กับน้ำมันปิโตรเลียม",
       [FRAC, O8] + LEGAL, V, T3 % "126" + " (เฉพาะผลิตภัณฑ์สารป้องกันกำจัดเชื้อราที่มีกำมะถันเป็นองค์ประกอบ)"),
    ai("mancozeb", "mancozeb", "แมนโคเซบ", FUN, "FRAC", "M 03", "", "Dithiocarbamates and relatives", OK,
       EXPORT, [FRAC, D62, FR69] + LEGAL, V, T3 % "539"),
    ai("carbendazim", "carbendazim", "คาร์เบนดาซิม", FUN, "FRAC", "1", "", "MBC-fungicides: benzimidazoles", OK,
       "กลุ่มเสี่ยงดื้อสูง; " + EXPORT, [FRAC, D62, FR69] + LEGAL, V, T3 % "ตามบัญชี"),
    ai("benomyl", "benomyl", "เบโนมิล", FUN, "FRAC", "1", "", "MBC-fungicides: benzimidazoles", OK,
       "กลุ่มเสี่ยงดื้อสูง; " + EXPORT, [FRAC, D62, FR69] + LEGAL, V, T3 % "339"),
    ai("hexaconazole", "hexaconazole", "เฮกซะโคนาโซล", FUN, "FRAC", "3", "", "DMI-fungicides: triazoles", OK,
       "", [FRAC, D62] + LEGAL, V, T3 % "680"),
    ai("tebuconazole", "tebuconazole", "ทีบูโคนาโซล", FUN, "FRAC", "3", "", "DMI-fungicides: triazoles", OK,
       "", [FRAC, D62] + LEGAL, V, T3 % "271"),
    ai("flutriafol", "flutriafol", "ฟลูไตรอะฟอล", FUN, "FRAC", "3", "", "DMI-fungicides: triazoles", OK,
       "", [FRAC, D62] + LEGAL, V, GRP_F),
    ai("prochloraz", "prochloraz", "โพรคลอราซ", FUN, "FRAC", "3", "", "DMI-fungicides: imidazoles", OK,
       "", [FRAC, D62] + LEGAL, V, T3 % "375"),
    ai("azoxystrobin", "azoxystrobin", "อะซอกซีสโตรบิน", FUN, "FRAC", "11", "", "QoI-fungicides: methoxy-acrylates", OK,
       "กลุ่มเสี่ยงดื้อสูง ควรจำกัดจำนวนครั้งต่อฤดูและสลับกับสารออกฤทธิ์หลายตำแหน่ง", [FRAC, D62] + LEGAL, V, T3 % "586"),
    ai("trifloxystrobin", "trifloxystrobin", "ไตรฟลอกซีสโตรบิน", FUN, "FRAC", "11", "", "QoI-fungicides: oximino-acetates", OK,
       "กลุ่มเสี่ยงดื้อสูง", [FRAC, D62] + LEGAL, V, T3 % "257"),
    ai("pyraclostrobin", "pyraclostrobin", "ไพราโคลสโตรบิน", FUN, "FRAC", "11", "", "QoI-fungicides: methoxy-carbamates", OK,
       "กลุ่มเสี่ยงดื้อสูง", [FRAC, K64] + LEGAL, V, T3 % "401" + " ยังไม่พบคำแนะนำทางการของรัฐให้ใช้กับทุเรียน มีเฉพาะผลทดสอบในห้องปฏิบัติการ"),
    ai("pyrazophos", "pyrazophos", "ไพราโซฟอส", FUN, "FRAC", "6", "", "Phosphoro-thiolates", NOREG,
       "ไม่มีผลิตภัณฑ์ที่มีทะเบียนในไทย ห้ามแนะนำ", [FRAC, D62, REGDB] + LEGAL, V,
       T3 % "404" + " ไม่ได้ถูกห้ามตามบัญชีวัตถุอันตราย แต่ไม่พบในฐานข้อมูลทะเบียนกรมวิชาการเกษตร ปี 2554-2569 เลย (ตรวจ 9 ธ.ค. 2569) "
       "จึงถอดออกจาก recommendations.csv ตามที่เจ้าของตัดสินใจ (เอกสารโรคทุเรียน 2562 เคยแนะนำสำหรับโรคราแป้ง ทั้งในบทโรคและปฏิทินรายเดือน)"),
    ai("penthiopyrad", "penthiopyrad", "เพนทิโอไพแรด", FUN, "FRAC", "7", "", "SDHI: pyrazole-4-carboxamides", OK,
       "กลุ่มเสี่ยงดื้อปานกลางถึงสูง", [FRAC, D62] + LEGAL, V, GRP_F),
    ai("trichoderma_spp", "Trichoderma spp.", "เชื้อราไตรโคเดอร์มา", BIO, "FRAC", "BM 02", "", "Microbial: fungal (Trichoderma spp.)", OK,
       "กรมวิชาการเกษตร (2562) ห้ามผสมชีวภัณฑ์กับสารป้องกันกำจัดศัตรูพืชในถังเดียวกัน ให้ใช้เดี่ยว",
       [FRAC, D62] + LEGAL, V,
       "บัญชี 1.1 ระบุ ไตรโคเดอร์มา ฮาร์เซียนัม (Trichoderma harzianum) เป็นวัตถุอันตรายชนิดที่ 2 (ลำดับที่ 247); FRAC ระบุรายสายพันธุ์ เอกสารกรมวิชาการเกษตรไม่ได้ระบุสายพันธุ์"),
    ai("bacillus_subtilis", "Bacillus subtilis", "เชื้อแบคทีเรียบาซิลลัส ซับทิลิส", BIO, "FRAC", "BM 02", "", "Microbial: bacterial (Bacillus spp.)", OK,
       "กรมวิชาการเกษตร (2562) ห้ามผสมชีวภัณฑ์กับสารป้องกันกำจัดศัตรูพืชในถังเดียวกัน ให้ใช้เดี่ยว",
       [FRAC, D62] + LEGAL, V,
       "บัญชี 1.1 ระบุ บาซิลลัส ซับทิลิส เป็นวัตถุอันตรายชนิดที่ 2 (ลำดับที่ 310); FRAC ระบุรายสายพันธุ์ เอกสารกรมวิชาการเกษตรไม่ได้ระบุสายพันธุ์"),
    ai("luminous_mushroom", "luminous mushroom (species not stated in source)", "ก้อนเชื้อเห็ดเรืองแสง", BIO, "", "", "", "", UNK,
       "", [D62], V,
       "เอกสารกรมวิชาการเกษตร (2562) ไม่ได้ระบุชื่อวิทยาศาสตร์ ไม่อยู่ในตาราง FRAC 2026 จึงเว้นรหัสกลุ่ม ไม่ได้ตรวจสถานะตามกฎหมายและแหล่งจำหน่าย"),
]
# tidy the generic placeholder used for list order numbers that were not read individually
AIS = [tuple(x.replace("(ลำดับที่ ตามบัญชี) ", "") if isinstance(x, str) else x for x in row) for row in AIS]

# ---------------------------------------------------------------- 2026-12-09: app columns (durian-expert)
# once_per_generation, rainfast_hours, bee_toxicity, bee_verified. The source of each value is added to the
# row's source_ids and explained in notes, so every value can be traced.
S66_MITE = ("doa_safe_2566 PDF หน้า 236 บรรทัด 26098-26102: ไรแดงและไรขาวมีชั่วอายุขัยประมาณ 14 วัน สารฆ่าไรที่มีระยะเวลา"
            "ประสิทธิภาพนานกว่าชั่วอายุขัยใช้ได้ 1 ครั้งในแต่ละรอบหมุนเวียน")
ONCE = {  # id -> (value, note)
    "hexythiazox": ("1", "once_per_generation = 1: " + S66_MITE + "; เฮกซีไทอะซอกซ์ 1.8% EC 40 มล./น้ำ 20 ลิตร ป้องกันกำจัดไรแดงแอฟริกัน "
                    "72-92% นาน 21 วัน ยาวกว่า 14 วัน (doa_safe_2566 PDF หน้า 109 บรรทัด 12137-12150) ข้อจำกัด: ตัวเลขนี้อยู่ในตารางมะละกอ "
                    "ไม่ใช่ทุเรียน แต่เป็นไรชนิดเดียวกัน ตารางทุเรียน (PDF หน้า 95) ไม่ระบุระยะเวลาประสิทธิภาพ"),
    "amitraz": ("", "once_per_generation เว้นว่าง: อะมิทราซ 20% EC ป้องกันกำจัดไรแดงแอฟริกันนาน 10 วัน (doa_safe_2566 PDF หน้า 109 "
                "บรรทัด 12167-12180 ตารางมะละกอ) สั้นกว่าชั่วอายุขัยไร 14 วัน จึงไม่เข้าเงื่อนไข 1 ครั้งต่อรอบ"),
    "propargite": ("1", "once_per_generation = 1 (คำตัดสินเจ้าของ Q37 11 ธ.ค. 2569): " + S66_MITE + "; chomchaj1999_ppc (บทคัดย่อ AGRIS) "
                   "ทดสอบบนทุเรียน จันทบุรี 2 แปลง พ่น 1 ครั้ง โพรพาร์ไกต์คุมไรแดงแอฟริกันได้ 90.6% ที่ 28 วันหลังพ่น ยาวกว่าชั่วอายุไร 14 วัน "
                   "จึงเข้าเงื่อนไข 1 ครั้งต่อรอบ " + INF + "; ข้อจำกัด: งานปี 2542 อ่านเฉพาะบทคัดย่อ บทคัดย่อเดียวกันรายงานว่าพบไรดื้อสารฆ่าไรบางชนิดในแปลงแล้ว "
                   "ประสิทธิภาพปัจจุบันอาจต่ำกว่านี้; doa_safe_2566 และ doa_insect_2562 ไม่ระบุระยะเวลาประสิทธิภาพของสารนี้"),
}
ONCE_SRC = {"propargite": ["chomchaj1999_ppc", S66]}
# max_per_year (2026-12-11 owner decision, "ใช่ทั้งหมด"): sources disagree, the app uses the safer combination
MAX_YEAR = {  # id -> (value, note)
    "hexythiazox": ("2", "max_per_year = 2: แหล่งข้อมูลขัดแย้งกัน doa_safe_2566 PDF หน้า 236 บรรทัด 26098-26102 ให้ใช้ 1 ครั้งต่อรอบหมุนเวียน "
                    "(ทุกชั่วอายุไร 14 วัน) แต่ตารางส้มของเอกสารเดียวกัน (PDF หน้า 122 บรรทัด 13881-13897 เฮกซีไทอะซอกซ์ 1.8% EC) "
                    "ให้ใช้เพียง 1-2 ครั้งต่อปีเท่านั้นเพราะไรแดงแอฟริกันและไรเหลืองส้มต้านทานสารกลุ่มนี้ได้; คำตัดสินเจ้าของ 11 ธ.ค. 2569 "
                    "ใช้ทั้งสองเพดานพร้อมกัน (once_per_generation = 1 และ max_per_year = 2) เป็นค่าที่ปลอดภัยกว่า; ข้อจำกัด: ตัวเลขต่อปีมาจากตารางส้ม ไม่ใช่ทุเรียน"),
}
RAIN_NOTE = ("rainfast_hours 24: doa_insect_2562 PDF หน้า 76 บรรทัด 2384-2386 ระบุว่าไม่ควรพ่นสารฆ่าแมลงและไรเมื่อพยากรณ์ว่า"
             "อีก 24 ชั่วโมงจะมีฝน เป็นค่าทั่วไปของสารฆ่าแมลงและไรทุกชนิด ไม่ใช่ค่าเฉพาะสาร ฉลากบางผลิตภัณฑ์อาจกำหนดสั้นกว่า "
             "ใช้ค่านี้เพราะปลอดภัยกว่า")
RAIN_NONE = ("rainfast_hours เว้นว่าง: ยังไม่พบหลักฐานที่ตรวจสอบได้เรื่องช่วงปลอดฝนของสารป้องกันกำจัดโรคพืชและชีวภัณฑ์ "
             "ใน doa_disease_2562 และ frac_code_list_2026 ควรอ่านจากฉลาก")
BEE_V = {  # "มีพิษร้ายแรงต่อผึ้ง" printed next to the substance in the durian table, doa_safe_2566 PDF หน้า 93-95
    "imidacloprid": "บรรทัด 10018 และ 10187",
    "dinotefuran": "บรรทัด 9999",
    "clothianidin": "บรรทัด 10085 และ 10172",
    "acetamiprid": "บรรทัด 10200",
}
# bee_toxicity for the other substances (owner "ใช่ทั้งหมด" Q43, 11 Dec 2569; docs/research/interval-gaps-research.md หัวข้อ 5).
# Values: high / moderate / low (empty = not found). Level set from honeybee contact LD50 with the EPA bands
# (epa_eco_effects, ncda_label_pollinator): < 2 ug/bee high, 2 to < 11 moderate, >= 11 low. PPDB's own words
# (Moderate = 1-100 ug, ppdb_bg_2026) are NOT used. Where data are not enough, the more cautious level is used and
# bee_verified = 0. PPDB/BPDB numbers below = report page (sitem.herts.ac.uk/aeru/ppdb/en/Reports/<n>.htm).
BEE_RULE = "เกณฑ์ EPA จาก contact LD50 (epa_eco_effects; ncda_label_pollinator): น้อยกว่า 2 = high, 2 ถึงน้อยกว่า 11 = moderate, ตั้งแต่ 11 = low หน่วยไมโครกรัมต่อผึ้ง"
BEE_CRIT = ["epa_eco_effects", "ncda_label_pollinator"]
PP, NC, RT = "ppdb_2026", "ncda_traffic_light", "epa_rt25"
BEE = {  # id -> (level, bee_verified, [sources], note)
    "thiamethoxam": ("high", "1", [PP, NC, S66], "PPDB 631 contact 0.024 oral 0.005; NCDA Highly toxic; doa_safe_2566 บรรทัด 11454 (ตารางมะม่วง) มีพิษสูงต่อผึ้ง; RT25 ประมาณ 48 ชม."),
    "lambda_cyhalothrin": ("high", "1", [PP, NC, S66], "PPDB 415 contact 0.038 oral 0.91; NCDA; doa_safe_2566 บรรทัด 11380 มีพิษสูงต่อผึ้ง; ผสมถังกับ DMI (FRAC 3) เพิ่มพิษต่อผึ้ง"),
    "deltamethrin": ("high", "1", [PP, NC, RT], "PPDB 205 contact 0.0015 oral 0.07; NCDA; RT25 5-34 ชม. ขึ้นกับอัตรา"),
    "beta_cyfluthrin": ("high", "1", [PP, NC, RT], "PPDB 74 contact 0.012 oral 0.05; NCDA และ RT25 (มากกว่า 240 ชม.) เป็นค่าของ cyfluthrin สารแม่"),
    "carbaryl": ("high", "1", [PP, NC, RT], "PPDB 115 contact 0.14 oral มากกว่า 0.21; NCDA; RT25 มากกว่า 42 ชม."),
    "carbosulfan": ("high", "1", [PP], "PPDB 121 contact 0.18 oral 1.04 (แหล่งเดียว)"),
    "diazinon": ("high", "1", [PP, NC, RT], "PPDB 212 contact 0.13 oral 0.09; NCDA; RT25 ประมาณ 42 ชม."),
    "malathion": ("high", "1", [PP, NC, RT], "PPDB 421 contact 0.16 oral 0.40; NCDA; สูตร ULV RT25 154 ชม."),
    "chlorpyrifos": ("high", "1", [PP, NC, RT], "PPDB 154 contact 0.068 oral 0.15; NCDA; ห้ามใช้ในไทยแล้ว เก็บไว้อ้างอิง"),
    "fipronil": ("high", "1", [PP, "npic_fipronil_2009"], "PPDB 316 contact 0.0059 oral 0.00417; NPIC highly toxic to honeybees by contact and ingestion"),
    "flonicamid": ("low", "1", [PP, NC, S66], "PPDB 321 contact มากกว่า 100 oral มากกว่า 60.5; NCDA; doa_safe_2566 บรรทัด 11439 มีพิษน้อย"),
    "buprofezin": ("low", "1", [PP, NC, S66], "PPDB 100 contact มากกว่า 200 oral มากกว่า 163.5; NCDA; doa_safe_2566 บรรทัด 11424 มีพิษน้อย"),
    "pymetrozine": ("low", "1", [PP, NC, S66], "PPDB 562 contact มากกว่า 100 oral มากกว่า 62.7; NCDA; doa_safe_2566 บรรทัด 11409 มีพิษน้อย"),
    "petroleum_oil": ("low", "1", [PP, NC], "PPDB 1376, 878, 965 (paraffin oil) contact มากกว่า 96.5 ถึง 244 แล้วแต่ CAS; NCDA Mineral oil; ต้องดู CAS บนฉลาก"),
    "propargite": ("low", "1", [PP, NC], "PPDB 547 contact 47.9 oral มากกว่า 100; NCDA"),
    "amitraz": ("low", "1", [PP, NC, RT], "PPDB 30 contact 50 (ข้อมูลระดับ L3); NCDA; RT25 0 ชม."),
    "hexythiazox": ("low", "1", [PP, NC], "PPDB 385 contact มากกว่า 200 oral มากกว่า 112; NCDA"),
    "metalaxyl": ("low", "1", [PP, NC], "PPDB 444 contact 200 oral 269; NCDA"),
    "fosetyl_aluminium": ("low", "1", [PP, NC], "PPDB 363 contact มากกว่า 100 oral มากกว่า 108.5; NCDA"),
    "phosphonic_acid": ("low", "1", [PP], "PPDB 1738 (potassium phosphonates) oral มากกว่า 145 ไม่มีค่าทางสัมผัส (แหล่งเดียว)"),
    "copper_oxychloride": ("low", "1", [PP, "epa_copper_red_2006", "epa_copper_facts_2008", NC], "PPDB 177 contact 44.3 oral 12.1 (ค่าทางปากใกล้ขอบ 11); EPA practically nontoxic"),
    "copper_hydroxide": ("low", "1", [PP, "epa_copper_red_2006"], "PPDB 175 contact มากกว่า 44.46 oral 49.0; EPA พูดถึงทองแดงรวม"),
    "cuprous_oxide": ("low", "1", [PP, NC, "epa_copper_red_2006"], "PPDB 176 contact มากกว่า 22.0 oral มากกว่า 116"),
    "sulfur": ("low", "1", [PP, "epa_sulfur_red_1991"], "PPDB 605 contact มากกว่า 100 oral มากกว่า 106.8; EPA practically non-toxic"),
    "mancozeb": ("low", "1", [PP, NC], "PPDB 424 contact มากกว่า 85.3 oral มากกว่า 110; NCDA"),
    "carbendazim": ("low", "1", [PP, NC], "PPDB 116 contact มากกว่า 50 oral มากกว่า 100; NCDA"),
    "benomyl": ("moderate", "1", [PP, NC], "PPDB 66 contact 10 (ระดับ F3); NCDA Moderately toxic"),
    "hexaconazole": ("low", "1", [PP], "PPDB 382 contact มากกว่า 100 oral มากกว่า 100 (แหล่งเดียว); DMI ห้ามผสมถังกับไพรีทรอยด์/นีโอนิโคตินอยด์ช่วงดอก " + INF),
    "tebuconazole": ("low", "1", [PP], "PPDB 610 contact มากกว่า 200 oral มากกว่า 83.05 (แหล่งเดียว); DMI เตือนผสมถังเหมือนเฮกซะโคนาโซล " + INF),
    "flutriafol": ("moderate", "0", [PP], "PPDB 353 contact มากกว่า 50 oral มากกว่า 2.0 แต่ PPDB ติดธง R10 (contact หรือ oral ไม่เกิน 2) ดูเฉพาะ contact จะเป็น low "
                   "คำตัดสินเจ้าของ Q43 ใช้ระดับที่เตือนมากกว่า (moderate) จึงตั้ง bee_verified = 0"),
    "prochloraz": ("low", "1", [PP], "PPDB 536 contact 141.3 oral มากกว่า 101 (แหล่งเดียว); DMI เตือนผสมถัง " + INF),
    "azoxystrobin": ("low", "1", [PP, NC], "PPDB 54 contact มากกว่า 200 oral มากกว่า 25; NCDA"),
    "trifloxystrobin": ("low", "1", [PP, NC], "PPDB 664 contact มากกว่า 200 oral มากกว่า 200; NCDA"),
    "pyraclostrobin": ("low", "1", [PP, NC], "PPDB 564 contact มากกว่า 100 oral มากกว่า 110; NCDA (อนุมานหมวดจากตำแหน่งในตาราง)"),
    "pyrazophos": ("high", "0", [PP], "PPDB 566 contact มากกว่า 0.25 (ขอบล่างเท่านั้น ระดับ L3 ธง R10) จัดระดับจากตัวเลขไม่ได้ "
                   "คำตัดสินเจ้าของ Q43 ถือว่าพิษสูงไว้ก่อน จึงตั้ง bee_verified = 0"),
    "penthiopyrad": ("low", "1", [PP], "PPDB 1210 contact มากกว่า 500 oral มากกว่า 500 (แหล่งเดียว)"),
    "trichoderma_spp": ("low", "1", ["bpdb_2026", "epa_trichoderma_2007"], "BPDB 2524, 2043, 2036, 2041, 2044, 2035 (ค่าต่างตามสายพันธุ์ เช่น T25 มากกว่า 100 ในรูปผลิตภัณฑ์); EPA not expected to harm honey bees; ดูสายพันธุ์บนฉลาก"),
    "bacillus_subtilis": ("low", "1", ["bpdb_2026"], "BPDB 2474, 56, 3220 (GB03 มากกว่า 100) แหล่งเดียว; ดูสายพันธุ์บนฉลาก"),
}
ACET_NOTE = (" | แหล่งข้อมูลขัดแย้งกัน: doa_safe_2566 หน้า 95 บรรทัด 10200 (ตารางทุเรียน) มีพิษร้ายแรงต่อผึ้ง แต่หน้า 104 บรรทัด 11472 "
             "(ตารางมะม่วง) มีพิษปานกลางต่อผึ้ง คำตัดสินเจ้าของ Q43 คง high (เตือนมากกว่า)")
assert not set(BEE) & set(BEE_V)
# Registration / ban re-check 11 Dec 2569 (owner request). Ban = thai_status BAN (red); none found, statuses unchanged.
_REG = ("ตรวจสถานะห้ามใช้ 11 ธ.ค. 2569: ไม่พบชื่อสารนี้ในรายการวัตถุอันตรายทางการเกษตรที่ได้ประกาศห้ามใช้แล้วของกรมวิชาการเกษตร "
        "(doa_ard_banned_list ตารางที่ 1-8 ถึงประกาศฉบับที่ 6 พ.ศ. 2563) และไม่พบการเปลี่ยนเป็นวัตถุอันตรายชนิดที่ 4 ในประกาศฉบับที่ 7-8 "
        "(doa_ard_haz_index, moi_haz_list8_2568); ค้นเว็บภาษาไทยและอังกฤษไม่พบประกาศยกเลิกทะเบียนหรือคำสั่งห้ามใช้ จึงไม่ตั้งเป็น ห้ามใช้; ")
REG_CHECK = {
    "benomyl": _REG + "ฐานข้อมูลทะเบียน doa_ard_reg_db_2569 ยังมีทะเบียนที่ไม่หมดอายุ (ล่าสุดหมดอายุ 5 พ.ค. 2575 ดู registered_products.csv) thai_status คง ใช้ได้",
    "carbosulfan": _REG + "ทะเบียนทุกรายการหมดอายุตามกำหนด (ล่าสุด 19 ก.ค. 2566) ไม่มีวันยกเลิกในฐานข้อมูล thai_status คง ไม่มีทะเบียนที่ใช้ได้",
    "pyrazophos": _REG + "ไม่เคยพบทะเบียนในฐานข้อมูลปี 2554-2569 thai_status คง ไม่มีทะเบียนที่ใช้ได้",
}

def _app_cols(a):
    aid, typ, status = a[0], a[3], a[8]
    srcs, notes = a[10].split(";"), [a[12]] if a[12] else []
    once, maxy = "", ""
    if aid in MAX_YEAR:
        maxy, n = MAX_YEAR[aid]
        notes.append(n)
    if aid in ONCE:
        once, n = ONCE[aid]
        notes.append(n)
        for s in ONCE_SRC.get(aid, []):
            if s not in srcs:
                srcs.append(s)
    if typ in (INS, ACA) and status != BAN:
        rain = "24"
        notes.append(RAIN_NOTE)
        if I62 not in srcs:
            srcs.append(I62)
    else:
        rain = ""
        if status != BAN:
            notes.append(RAIN_NONE)
    if aid in BEE_V:
        bee, bv = "high", "1"
        notes.append("bee_toxicity high ยืนยันจากแหล่งที่เปิดอ่าน: doa_safe_2566 " + BEE_V[aid] + " มีพิษร้ายแรงต่อผึ้ง"
                     + (ACET_NOTE if aid == "acetamiprid" else ""))
        if S66 not in srcs:
            srcs.append(S66)
    elif aid in BEE:
        bee, bv, bsrc, bnote = BEE[aid]
        notes.append("bee_toxicity %s (bee_verified = %s, เข้าถึง 11 ธ.ค. 2569): %s | %s" % (bee, bv, bnote, BEE_RULE))
        for s in bsrc + BEE_CRIT:
            if s not in srcs:
                srcs.append(s)
    else:
        bee, bv = "", "0"
        notes.append("bee_toxicity เว้นว่าง: ยังไม่พบหลักฐานที่ตรวจสอบได้ในแหล่งที่เปิดอ่าน (ไม่ได้ค้น เพราะแหล่งไม่ระบุชนิดเชื้อ)")
    if aid in REG_CHECK:
        notes.append(REG_CHECK[aid])
        if "doa_ard_banned_list" not in srcs:
            srcs.append("doa_ard_banned_list")
    status_v = C if aid in MAX_YEAR else a[11]  # conflicting sources behind max_per_year -> row status C
    return a[:10] + (";".join(srcs), status_v, " | ".join(notes), once, rain, bee, bv, maxy)

AIS = [_app_cols(a) for a in AIS]
assert next(a for a in AIS if a[0] == "acetamiprid")[15] == "high"

# ---------------------------------------------------------------- pests
def pest(id_, typ, th, alt, sci, grp, part, stage, sym, cond, nonchem, srcs, ver, notes=""):
    return (id_, typ, th, alt, sci, grp, part, stage, sym, cond, nonchem, ";".join(srcs), ver, notes)

DIS, INSECT, MITE, OTHER = "โรค", "แมลง", "ไร", "สัตว์ศัตรูอื่น"
PESTS = [
    pest("phytophthora_root_foot_rot", DIS, "โรครากเน่าและโคนเน่า", "รากเน่าโคนเน่า; ไฟทอฟธอรา",
         "Phytophthora palmivora", "เชื้อราชั้นต่ำ (โอโอไมซีต)", "ราก; โคนต้น; ลำต้น; กิ่ง; ใบ", "ทุกระยะ รุนแรงช่วงฝนตกชุก",
         "ใบปลายกิ่งซีดไม่เป็นมัน เหี่ยวลู่ เหลืองและร่วง รากฝอยเน่าเปลือกล่อนเป็นสีน้ำตาล กิ่งหรือโคนต้นมีคราบน้ำและหยดของเหลวสีน้ำตาลแดง ถากดูเนื้อไม้ใต้เปลือกเป็นสีน้ำตาล ใบอ่อนช้ำดำคล้ายน้ำร้อนลวก มักพบรูมอดเจาะร่วมด้วย",
         "ฝนตกชุก ความชื้นสูง น้ำท่วมขัง ดินเป็นกรดจัด (ดินที่พบโรคมักมี pH ประมาณ 4-4.5) เชื้อแพร่ทางน้ำ ลม ฝน และพักตัวในดินได้นาน",
         "ทำแปลงให้ระบายน้ำดี; ปรับ pH ดินเป็น 5.5-6.5 ด้วยปูนขาวหรือโดโลไมท์; ใส่ปุ๋ยคอกปุ๋ยหมัก; เลี่ยงการทำให้รากและลำต้นเป็นแผล; ตัดแต่งและนำส่วนที่เป็นโรคไปทำลายนอกแปลง; ทำความสะอาดเครื่องมือด้วยคลอร็อกซ์ 10% หรือแอลกอฮอล์ 70%; ใช้ต้นตอพื้นเมืองหรือเสริมราก; ใช้เชื้อราไตรโคเดอร์มา เชื้อ Bacillus subtilis และก้อนเชื้อเห็ดเรืองแสง; ขุดต้นที่ตายออกและตากดิน",
         [D62], V, "เชื้อสาเหตุเดียวกับโรคผลเน่า แยกรายการเพราะคำแนะนำและ PHI ต่างกัน"),
    pest("phytophthora_fruit_rot", DIS, "โรคผลเน่า", "ผลเน่าไฟทอฟธอรา",
         "Phytophthora palmivora", "เชื้อราชั้นต่ำ (โอโอไมซีต)", "ผล", "ผลอ่อนถึงเก็บเกี่ยว พบมากช่วง 1 เดือนก่อนเก็บเกี่ยวและระหว่างบ่ม",
         "จุดแผลเล็กสีน้ำตาลดำบนผล ขยายใหญ่ตามการสุก ความชื้นสูงพบเส้นใยสีขาวบนแผล อาการรุนแรงผลเน่าร่วงก่อนกำหนด",
         "ฝนตกชุกหรือความชื้นในอากาศสูงช่วงใกล้เก็บเกี่ยว แปลงที่มีต้นเป็นโรครากเน่าและโคนเน่ามาก ผลสัมผัสดิน",
         "ตัดผลเป็นโรคและเก็บผลเน่าที่ร่วงไปทำลายนอกแปลง; ไม่ให้ผลสัมผัสดินขณะเก็บเกี่ยว ปูกระสอบหรือวัสดุสะอาด; ระวังบาดแผลขณะขนย้าย; ทำความสะอาดเครื่องมือ; จัดการโรครากเน่าและโคนเน่าไปพร้อมกัน",
         [D62], V, "เชื้อสาเหตุเดียวกับโรครากเน่าและโคนเน่า"),
    pest("rhizoctonia_leaf_blight", DIS, "โรคใบติดหรือใบไหม้", "ใบติด",
         "Rhizoctonia solani", "เชื้อรา", "ใบ; กิ่ง", "ระยะใบอ่อน ช่วงฤดูฝน",
         "แผลคล้ายน้ำร้อนลวกบนใบ ขยายเป็นสีน้ำตาลรูปร่างไม่แน่นอน เส้นใยคล้ายใยแมงมุมยึดใบติดกัน ใบแห้งค้างเป็นกระจุกแล้วร่วง เกิดเป็นหย่อม ๆ กิ่งแห้ง",
         "ความชื้นสูง ทรงพุ่มหนาทึบ ต้นสมบูรณ์สูง ปุ๋ยไนโตรเจนสูง พบมากในพันธุ์ชะนีและหมอนทอง เชื้อพักตัวในดินและเศษซากพืช",
         "ตัดแต่งทรงพุ่มให้โปร่ง; กำจัดวัชพืชลดความชื้นใต้ทรงพุ่ม; ลดปุ๋ยไนโตรเจนในแปลงที่ระบาดประจำ; ตัดส่วนเป็นโรคและเก็บใบร่วงไปทำลายนอกแปลง",
         [D62], V),
    pest("pink_disease", DIS, "โรคราสีชมพู", "",
         "Corticium salmonicolor", "เชื้อรา", "กิ่ง; ลำต้น", "ฤดูฝน",
         "ใบเหลืองร่วงเป็นหย่อม ๆ คล้ายกิ่งแห้งหรือโคนเน่า เส้นใยสีขาวคลุมกิ่งหรือลำต้น ต่อมาเป็นสีครีมถึงชมพูอ่อน ถากดูเนื้อไม้แห้งเป็นสีน้ำตาล",
         "ความชื้นสูง กิ่งซ้อนทับหนาแน่น ขาดการตัดแต่งและดูแล",
         "ตัดแต่งทรงพุ่มให้โปร่ง; กำจัดวัชพืช; ตัดกิ่งเป็นโรคไปทำลายนอกแปลงหรือเฉือนเปลือกส่วนที่เป็นโรคออก",
         [D62], V, "ชาวสวนมักเรียกเชื้อรากลุ่ม Nectriaceae สีชมพูส้มบนกิ่งว่าราสีชมพูเช่นกัน ซึ่งเป็นคนละเชื้อ ดูรายการ fusarium_dieback"),
    pest("powdery_mildew", DIS, "โรคราแป้ง", "",
         "Oidium sp.", "เชื้อรา", "ช่อดอก; ผลอ่อน; ผล", "ระยะดอกถึงผลแก่",
         "ผงสีขาวคล้ายฝุ่นแป้งคลุมกลีบดอกและผล ผลอ่อนร่วง ผิวผลเป็นสีน้ำตาลแดงไม่เป็นมัน หนามมีรอยแตกเล็ก ๆ",
         "อากาศแห้งแล้งและเย็น สวนใกล้สวนยางพาราหรือป่า พบมาก ก.พ.-เม.ย. (ภาคตะวันออก) และ มิ.ย.-ก.ค. (ภาคใต้)",
         "สำรวจผลในแปลงสม่ำเสมอช่วงอากาศแห้งและเย็น (เอกสารไม่ได้ระบุวิธีที่ไม่ใช้สารเคมีเฉพาะโรคนี้)",
         [D62, O8], V),
    pest("anthracnose", DIS, "โรคใบจุด ใบไหม้ หรือโรคแอนแทรคโนส", "แอนแทรคโนส; ใบไหม้",
         "Colletotrichum gloeosporioides", "เชื้อรา", "ใบ; อาจติดไปยังผลทำให้ผลเน่าหลังเก็บเกี่ยว", "ระยะใบอ่อน ต้นกล้า และช่วงต้นขาดน้ำในฤดูแล้งขณะออกดอกติดผล",
         "จุดแผลสีน้ำตาลบนใบ ไหม้จากขอบใบหรือปลายใบ เนื้อแผลสีน้ำตาลอ่อน ขอบแผลสีน้ำตาลเข้ม มีจุดดำเล็กเรียงเป็นวงซ้อน ใบไหม้ติดกิ่งไม่ร่วงง่าย กระจายทั่วต้น",
         "พืชอ่อนแอหรือขาดน้ำ ไนโตรเจนมากเกิน ความชื้นสะสม พบได้ทั้งฤดูฝนและฤดูแล้ง เห็นชัดในฤดูแล้ง",
         "ให้น้ำและธาตุอาหารเหมาะสม ไม่ใส่ไนโตรเจนมากเกิน; กำจัดวัชพืชให้อากาศถ่ายเท; ตัดใบและส่วนเป็นโรคไปทำลายนอกแปลง",
         [D62], V),
    pest("phomopsis_leaf_spot", DIS, "โรคใบจุด (โฟมอปซิส)", "ใบจุด",
         "Phomopsis durionis", "เชื้อรา", "ใบ", "ต้นกล้าและต้นเล็กในแปลงเพาะชำ ระยะแตกใบอ่อน",
         "จุดกลมหรือรีขนาดประมาณ 1 มิลลิเมตรคล้ายหัวเข็มหมุด กลางจุดสีขาวถึงน้ำตาล ล้อมด้วยสีเหลือง กระจายทั่วใบ",
         "ความชื้นสะสม มีแมลงระบาดทำให้เชื้อเข้าทำลายง่ายขึ้น",
         "ตัดแต่งกิ่งให้โปร่ง; กำจัดวัชพืช; ตัดใบเป็นโรคไปทำลายนอกแปลง",
         [D62], V, "เนื้อหาบทโรคใบจุด (หน้า 26) แนะนำเฉพาะวิธีเขตกรรม ไม่ได้ให้อัตราสาร แต่ตารางที่ 1 (หน้า 69) ของเอกสารเดียวกันระบุคาร์เบนดาซิม 50% WP และเบโนมิล 50% WP เป็นสารแนะนำสำหรับโรคนี้ ดูตารางคำแนะนำ"),
    pest("algal_leaf_spot", DIS, "โรคใบจุดสนิม หรือโรคใบจุดสาหร่าย", "จุดสาหร่าย; ใบจุดสนิม",
         "Cephaleuros virescens", "สาหร่ายสีเขียว", "ใบแก่; ก้านใบ; กิ่ง", "ทุกระยะ พบมากฤดูฝน",
         "จุดเล็กสีเขียวปนเทาขอบไม่เรียบนูนจากผิวใบ ต่อมาเป็นสีสนิมหรือน้ำตาลแดง ฟูคล้ายกำมะหยี่ ใบที่เป็นมากซีดเหลือง ที่กิ่งเปลือกแตกและแห้ง",
         "ความชื้นสูง ปลูกชิด ทรงพุ่มแน่นทึบ",
         "กำจัดวัชพืช; ตัดแต่งกิ่งให้โปร่งรับแสง; ตัดใบและส่วนเป็นโรคไปทำลายนอกแปลง",
         [D62], V),
    pest("sooty_mold", DIS, "โรคราดำ", "",
         "Polychaeton sp.; Tripospermum sp.", "เชื้อรา", "ใบ; กิ่ง; ผล", "ทุกระยะ เมื่อมีแมลงปากดูดระบาด",
         "คราบราสีดำบนใบ กิ่ง และผล เจริญบนสารเหนียวที่เพลี้ยแป้ง เพลี้ยหอย และเพลี้ยไก่แจ้ขับถ่าย ผิวผลไม่สวย",
         "ความชื้นสูง ทรงพุ่มแน่นทึบ มีเพลี้ยแป้ง เพลี้ยหอยเกล็ด หรือเพลี้ยไก่แจ้ระบาด",
         "กำจัดวัชพืช; พ่นน้ำเปล่าล้างคราบราและสารเหนียว; ป้องกันกำจัดแมลงปากดูดต้นเหตุ",
         [D62, O8], V, "การจัดการหลักคือควบคุมแมลงปากดูด ดูคำแนะนำของ mealybugs durian_scale durian_psyllid"),
    pest("fusarium_dieback", DIS, "โรคกิ่งแห้ง", "ราสีชมพู (ชื่อที่ชาวสวนเรียกเชื้อราสีขาวครีม ชมพู แดง หรือส้มบนกิ่ง); ฟิวซาเรียม",
         "Fusarium solani (งานวิจัย ม.เกษตรศาสตร์); Fusarium sp. ระยะสืบพันธุ์แบบอาศัยเพศอยู่ในกลุ่ม Nectriaceae (กรมวิชาการเกษตร)", "เชื้อรา", "กิ่ง; ลำต้น", "ไม่ระบุในแหล่งข้อมูล พบเชื้อราบนกิ่งมากเมื่ออากาศชื้นมาก",
         "กิ่งมีแผลแห้งสีน้ำตาล กิ่งแห้ง ใบเหลืองและร่วง (งานวิจัย); เชื้อราสีขาวครีมอมชมพู แดง หรือส้มคลุมกิ่ง สีเข้มกว่าโรคราสีชมพู มักพบร่วมกับแผลจากเชื้อ Phytophthora palmivora (กรมวิชาการเกษตร)",
         "อากาศชื้นมาก (กรมวิชาการเกษตร); เชื้อเจริญดีที่ 25-30 องศาเซลเซียส pH 6-7 ในห้องปฏิบัติการ (งานวิจัย)",
         "ตัดแต่งกิ่งสม่ำเสมอและบำรุงต้นให้แข็งแรง (งานวิจัย); ถากเปลือกส่วนที่ถูกทำลายออกจนถึงเนื้อไม้ดี (กรมวิชาการเกษตร)",
         [D62, K63, K64], C,
         "แหล่งข้อมูลต่างกันเรื่องบทบาทของเชื้อ: กรมวิชาการเกษตร (2562) ระบุว่าเชื้อกลุ่ม Nectriaceae ส่วนใหญ่เข้าทำลายซ้ำหลังเชื้อ P. palmivora ส่วนงานวิจัย ม.เกษตรศาสตร์ (2563) ยืนยัน F. solani เป็นสาเหตุโรคกิ่งแห้งจากการปลูกเชื้อ " + INF + " รวมไว้เป็นรายการเดียวเพราะกรมวิชาการเกษตรระบุว่าเป็นระยะมีเพศของ Fusarium sp. ควรส่งตัวอย่างตรวจห้องปฏิบัติการเพื่อแยกจากโรครากเน่าและโคนเน่า"),
    pest("durian_seed_borer", INSECT, "หนอนเจาะเมล็ดทุเรียน", "หนอนใต้; หนอนรู; หนอนมาเลย์",
         "Mudaria luteileprosa Holloway", "Lepidoptera: Noctuidae", "เมล็ด; ผล", "ระยะผลจนถึงเก็บเกี่ยว",
         "มองจากภายนอกสังเกตยาก หนอนเจาะกินเมล็ดและถ่ายมูลปนเนื้อ เมื่อโตเต็มที่เจาะรูกลมเส้นผ่านศูนย์กลาง 5-8 มิลลิเมตรออกมาเข้าดักแด้ในดิน",
         "ฝนช่วงต้นปีกระตุ้นให้ตัวเต็มวัยออกจากดักแด้ การขนย้ายเมล็ดพันธุ์จากแหล่งระบาด ระดับเศรษฐกิจ: พบตัวเต็มวัยในกับดักแสงไฟ 1 ตัว",
         "ไม่ขนย้ายเมล็ดจากแหล่งระบาด; ห่อผลด้วยถุงพลาสติกสีขาวขุ่น 40 x 75 เซนติเมตร เจาะก้นถุง ตั้งแต่ผลอายุ 6 สัปดาห์ถึงเก็บเกี่ยว; ใช้กับดักแสงไฟ black light ล่อตัวเต็มวัยและใช้ตรวจการระบาด",
         [I62, S66], V),
    pest("durian_psyllid", INSECT, "เพลี้ยไก่แจ้ทุเรียน", "เพลี้ยไก่ฟ้า",
         "Allocaridara malayensis (Crawford)", "Hemiptera: Psyllidae", "ใบอ่อน", "ระยะแตกใบอ่อน",
         "ตัวอ่อนมีปุยขาวคล้ายหางไก่ ดูดน้ำเลี้ยงใบอ่อนเป็นจุดเหลือง ใบหงิกงอ แห้งและร่วง มีสารเหนียวสีขาวและราดำตามมา",
         "ช่วงแตกใบอ่อน โดยเฉพาะเมื่อแตกใบไม่พร้อมกัน พันธุ์ชะนีเสียหายมากที่สุด ระดับเศรษฐกิจ: ยอดถูกทำลายมากกว่า 50% ต่อต้น หรือยอดที่พบไข่มากกว่า 20% ต่อต้น",
         "บังคับให้แตกใบอ่อนพร้อมกัน; พ่นเฉพาะต้นที่แตกใบอ่อนเพื่ออนุรักษ์ศัตรูธรรมชาติ (ด้วงเต่าลาย แมลงช้างปีกใส แตนเบียน Encyrtidae)",
         [I62, S66, O8], V,
         "เอกสารกรมวิชาการเกษตรปี 2562 และ 2566 สะกดสกุลว่า Allocarsidara ส่วนเอกสาร สวพ.8 และรายงานวิจัยของกรมฯ สะกดว่า Allocaridara"),
    pest("yellow_peach_moth", INSECT, "หนอนเจาะผล", "หนอนเจาะผลละหุ่ง",
         "Conogethes punctiferalis (Guenee)", "Lepidoptera: Crambidae", "ผล", "ผลอายุประมาณ 2 เดือนถึงเก็บเกี่ยว",
         "มีมูลและรังของหนอนบนเปลือกผลชัดเจน ผลเป็นแผล มีน้ำไหลเยิ้มเมื่อใกล้แก่ ผลอาจเน่าและร่วงจากเชื้อราเข้าซ้ำ พบมากบริเวณที่ผลติดกัน",
         "ผลติดกันเป็นกลุ่ม มีพืชอาศัยอื่นใกล้สวน (ลำไย ลิ้นจี่ เงาะ ทับทิม ละหุ่ง โกโก้) ระดับเศรษฐกิจ: ผลถูกทำลายมากกว่า 20% ต่อต้น",
         "เขี่ยตัวหนอนออกทำลาย; เก็บผลเน่าร่วงไปเผาหรือฝัง; ตัดแต่งผลไม่ให้ติดกันหรือใช้กิ่งไม้หรือกาบมะพร้าวคั่น; ห่อผลด้วยถุงมุ้งไนล่อน ถุงรีเมย์ หรือถุงพลาสติกสีขาวขุ่นเจาะรู ตั้งแต่ผลอายุ 6 สัปดาห์",
         [I62, S66], V),
    pest("mealybugs", INSECT, "เพลี้ยแป้ง (เพลี้ยแป้งแปซิฟิค และเพลี้ยแป้งกาแฟ)", "เพลี้ยแป้ง",
         "Planococcus minor (Maskell); Planococcus lilacinus (Cockerell)", "Hemiptera: Pseudococcidae", "ผล; กิ่ง; ช่อดอก; ใบอ่อน; ยอดอ่อน", "ระยะดอก ผลอ่อนถึงเก็บเกี่ยว และยอดอ่อน",
         "กลุ่มแมลงมีผงสีขาวคล้ายแป้ง ผลเล็กแคระแกร็น มีมูลหวานและราดำ มีมดคาบพาไป",
         "มีมดในสวน ระดับเศรษฐกิจ: ผลถูกทำลายมากกว่า 20% ต่อต้น",
         "ตัดส่วนที่ระบาดไปเผา; พ่นน้ำให้เพลี้ยแป้งหลุด; ป้องกันมดขึ้นต้น; อนุรักษ์ด้วงเต่าตัวห้ำ (Cryptolaemus montrouzieri, Scymnus sp., Nephus sp.)",
         [I62, O8], V,
         "รวมสองชนิดไว้แถวเดียวตามที่เอกสารกรมวิชาการเกษตรจัดการเป็นกลุ่มเดียวและแยกในแปลงไม่ได้ เอกสาร สวพ.8 ระบุ Pseudococcus cryptus Hampel เพิ่มอีกหนึ่งชนิด"),
    pest("chili_thrips", INSECT, "เพลี้ยไฟพริก", "เพลี้ยไฟ",
         "Scirtothrips dorsalis Hood", "Thysanoptera: Thripidae", "ดอก; ผลอ่อน; ใบอ่อน", "ช่วงดอก ผลอ่อน และใบอ่อน",
         "ใบอ่อนโค้ง แห้ง หงิกงอ ไหม้ ดอกแห้งเป็นสีน้ำตาลและร่วง ผลอ่อนหนามเป็นแผล ปลายหนามแห้ง ผลแคระแกร็น",
         "ช่วงแล้ง ธ.ค.-พ.ค. ตรงกับระยะออกดอกติดผล ระดับเศรษฐกิจ: ยอด ช่อดอก หรือผลอ่อนถูกทำลายมากกว่า 20% ต่อต้น (เอกสารปี 2562) เกณฑ์พ่น: มากกว่า 1 ตัวต่อยอด ช่อ หรือผล (เอกสารปี 2566)",
         "ตัดส่วนที่ถูกทำลายทิ้งเมื่อระบาดเล็กน้อย; ใช้กับดักกาวเหนียวสีเหลืองตรวจประชากร; อนุรักษ์แมงมุม ตัวอ่อนแมลงช้าง และเพลี้ยไฟตัวห้ำ",
         [I62, S66], V),
    pest("shot_hole_borer", INSECT, "มอดเจาะลำต้น", "มอด",
         "Xyleborus fornicatus (Eichhoff)", "Coleoptera: Scolytidae", "ลำต้น; กิ่ง", "ทุกระยะ",
         "รูพรุนตามโคนต้นและกิ่งใหญ่ ปากรูมีขุยมูลละเอียด ต้นเล็กอาจตาย รอยเจาะเป็นทางให้เชื้อรากเน่าโคนเน่าเข้าทำลาย",
         "มักระบาดร่วมกับโรครากเน่าและโคนเน่า ปีที่ฝนมากและตกชุก",
         "ตัดและเผากิ่งแห้งที่ถูกมอดทำลาย; ใช้กับดักกาวเหนียวพร้อมขวดน้ำส้มสายชูตรวจประชากร; จัดการโรครากเน่าและโคนเน่า",
         [I62, S66, O6], V,
         "สารเดียวที่เอกสารปี 2562 แนะนำคือคลอร์ไพริฟอสซึ่งห้ามใช้แล้ว จึงไม่มีคำแนะนำสารเคมีทางการที่ยังใช้ได้ "
         "ตรวจแล้ว (2026-12-09) ไม่มีคำแนะนำสารที่ยังใช้ได้ในแหล่งที่ตรวจ: เอกสารปี 2566 ไม่มีแถวมอดเจาะลำต้น เอกสาร สวพ.6 (2565) ให้พ่นกิ่งที่มีรูมอดด้วยสารฆ่าแมลงโดยไม่ระบุชื่อสาร " + MEM + " ชื่อวิทยาศาสตร์ปัจจุบันคือ Euwallacea fornicatus"),
    pest("durian_longhorn_borer", INSECT, "ด้วงหนวดยาวเจาะลำต้นทุเรียน", "ด้วงบ่าหนามจุดนูนดำ; หนอนด้วงหนวดยาว",
         "Batocera rufomaculata De Geer", "Coleoptera: Cerambycidae", "ลำต้น; กิ่งใหญ่", "ทุกระยะ",
         "ขุยไม้ละเอียดตามเปลือก คบไม้ และโคนต้น มีน้ำสีน้ำตาลแดงไหลเยิ้ม แกะเปลือกพบหนอนกัดกินใต้เปลือกหรือควั่นรอบต้น ต้นโทรม ใบเหลืองร่วง ยืนต้นตาย",
         "ตัวเต็มวัยออกวางไข่กลางคืน พบมากในพันธุ์หมอนทอง",
         "ตัดและเผาต้นที่ถูกทำลายรุนแรง; ส่องไฟจับตัวเต็มวัยช่วง 20.00 น. ถึงเช้ามืด หรือพันตาข่ายดักปลารอบต้น; ทำลายไข่และแกะจับหนอนเมื่อพบรอยแผลหรือขุย",
         [I62, S66], V),
    pest("durian_scale", INSECT, "เพลี้ยหอยเกล็ดทุเรียน", "เพลี้ยหอย",
         "Aulacaspis vitis Green", "Hemiptera: Diaspididae", "ใบ; กิ่ง; ตา; ขั้วผล", "ทุกระยะ",
         "แผ่นเกล็ดสีขาวขุ่นปกคลุมใบ กิ่ง ตา และขั้วผล ระบาดเป็นกลุ่ม ส่วนที่ถูกทำลายเหลืองหรือแห้งตาย",
         "ระดับเศรษฐกิจ: ใบถูกทำลายมากกว่า 20% ต่อต้น",
         "ตัดส่วนที่ถูกทำลายไปเผาเมื่อระบาดเล็กน้อย",
         [I62, S66], V),
    pest("durian_leafhopper", INSECT, "เพลี้ยจักจั่นฝอยทุเรียน", "เพลี้ยจักจั่นฝอย",
         "Amrasca durianae Hongsaprug", "Hemiptera", "ใบอ่อน", "ระยะใบอ่อน",
         "", "", "",
         [I62, S66], V,
         "เอกสารปี 2562 จัดเป็นศัตรูที่พบเป็นครั้งคราวและไม่ได้บรรยายอาการ เอกสารปี 2566 เพิ่มคำแนะนำสาร อันดับอนุมานจากสกุล"),
    pest("african_red_mite", MITE, "ไรแดงแอฟริกัน", "ไรแดง",
         "Eutetranychus africanus (Tucker)", "Prostigmata: Tetranychidae", "ใบ (หน้าใบเพสลาดและใบแก่)", "ทุกระยะ",
         "หน้าใบเป็นจุดประสีขาว มีคราบคล้ายผงฝุ่นสีขาว ใบซีดไม่เป็นมัน ระบาดรุนแรงใบร่วง กระทบการติดดอกและผล",
         "อากาศแห้งแล้งและลมแรง ประมาณ พ.ย.-ม.ค. ฝนทิ้งช่วง ระดับเศรษฐกิจ: ใบถูกทำลายมากกว่า 25% ต่อต้น",
         "ตรวจใบด้วยแว่นขยาย 10 เท่าช่วง ต.ค.-ม.ค.; อนุรักษ์ไรตัวห้ำและศัตรูธรรมชาติโดยลดการพ่นสารที่ไม่จำเป็น",
         [I62, S66], V),
]

OCC_NOTE = ("รายชื่อจากตารางที่ 2 กลุ่มแมลงและไรศัตรูที่พบเป็นครั้งคราว เอกสารไม่ได้บรรยายอาการ สภาพที่เอื้อ หรือการป้องกันกำจัด อันดับอนุมานจากสกุล "
            "| ตรวจแล้ว (2026-12-09) ไม่มีคำแนะนำสารในแหล่งที่ตรวจ: แมลง-ไรศัตรูทุเรียน 2562 (ตารางที่ 2 และตารางที่ 3) "
            "คำแนะนำการใช้สารอย่างปลอดภัย 2566 (ตารางทุเรียน หน้า 85-87) แมลงศัตรูไม้ผล 2557 (บทแมลงศัตรูทุเรียน) และการผลิตทุเรียนภาคใต้ตอนล่าง สวพ.8")
OCC = [
    ("leaf_beetle_aprosterna", INSECT, "ด้วงกินใบ", "Aprosterna pallida Fabricius", "Coleoptera", "ใบ", ""),
    ("root_grub_leucopholis", INSECT, "หนอนด้วงปีกแข็งกินรากทุเรียน", "Leucopholis sp.", "Coleoptera", "ราก", ""),
    ("flower_thrips_frankliniella", INSECT, "เพลี้ยไฟดอกไม้", "Frankliniella sp.", "Thysanoptera", "ผลอ่อน", " ต้นฉบับพิมพ์ชื่อสกุลว่า Frankiniella"),
    ("bean_flower_thrips", INSECT, "เพลี้ยไฟดอกถั่ว", "Megalurothrips sjostedti Trybom", "Thysanoptera", "ดอก", ""),
    ("thrips_coloratus", INSECT, "เพลี้ยไฟหลากสี", "Thrips coloratus Schmutz", "Thysanoptera", "ดอก", ""),
    ("hawaiian_flower_thrips", INSECT, "เพลี้ยไฟดอกไม้ฮาวาย", "Thrips hawaiiensis (Morgan)", "Thysanoptera", "ดอก", " เอกสารระบุว่าระบาดช่วงดอกบาน สำคัญรองจากเพลี้ยไฟพริก"),
    ("melon_thrips", INSECT, "เพลี้ยไฟฝ้าย", "Thrips palmi Karny", "Thysanoptera", "ดอก", ""),
    ("coconut_scale", INSECT, "เพลี้ยหอยเกล็ดมะพร้าว", "Aspidiotus destructor Signoret", "Hemiptera", "ใบ", ""),
    ("cotton_aphid", INSECT, "เพลี้ยอ่อนฝ้าย", "Aphis gossypii Glover", "Hemiptera", "ดอก; ใบอ่อน", ""),
    ("black_citrus_aphid", INSECT, "เพลี้ยอ่อนดำส้ม", "Toxoptera aurantii (Boyer de Fonscolombe)", "Hemiptera", "ใบอ่อน", ""),
    ("gold_dust_weevil", INSECT, "แมลงค่อมทอง", "Hypomeces squamosus (Fabricius)", "Coleoptera", "ใบ", " ต้นฉบับพิมพ์ชื่อชนิดว่า squamosua"),
    ("weevil_platytrachelus", INSECT, "ด้วงงวง", "Platytrachelus psittacinus Faust", "Coleoptera", "ใบ", ""),
    ("flower_caterpillar_autoba", INSECT, "หนอนกินดอก", "Autoba versicolor Walker", "Lepidoptera", "ดอก; ใบ", ""),
    ("flower_caterpillar_rapala", INSECT, "หนอนกินดอก", "Rapala dieneces dieneces (Hewitson)", "Lepidoptera", "ดอก", ""),
    ("hairy_caterpillar_suana", INSECT, "หนอนบุ้งกินใบ", "Suana concolor (Walker)", "Lepidoptera", "ใบ", ""),
    ("leaf_caterpillar_arctornis", INSECT, "หนอนกินใบ", "Arctornis cygna (Moore)", "Lepidoptera", "ใบ", ""),
    ("looper_athisma", INSECT, "หนอนคืบกินใบ", "Athisma scissuralis Moore", "Lepidoptera", "ใบ", ""),
    ("jelly_slug_caterpillar", INSECT, "ผีเสื้อหนอนวุ้น", "Chalcocelis albiguttatus (Snellen)", "Lepidoptera", "ใบ", ""),
    ("hairy_caterpillar_olene_inclusa", INSECT, "หนอนบุ้งกินใบ", "Olene inclusa (Walker)", "Lepidoptera", "ใบ", ""),
    ("leaf_caterpillar_erizada", INSECT, "หนอนกินใบ", "Erizada lichenaria Walker", "Lepidoptera", "ใบ", ""),
    ("remelana_butterfly", INSECT, "ผีเสื้อตาลคู่หางไหม้", "Remelana jangala ravata (Moore)", "Lepidoptera", "ผล", ""),
    ("tirathaba_fruit_borer", INSECT, "ผีเสื้อหนอนเจาะผล", "Tirathaba ruptilinea (Walker)", "Lepidoptera", "ผล", ""),
    ("cotton_bollworm", INSECT, "หนอนเจาะสมอฝ้าย", "Helicoverpa armigera (Hübner)", "Lepidoptera", "ดอก; ใบ", ""),
    ("flower_caterpillar_horaga", INSECT, "หนอนกินดอก", "Horaga onyx onyx (Moore)", "Lepidoptera", "ใบ", " ตารางต้นฉบับระบุส่วนที่ถูกทำลายว่าใบ แม้ชื่อไทยคือหนอนกินดอก"),
    ("leaf_caterpillar_daphnusa", INSECT, "หนอนกินใบ", "Daphnusa ocellaris Walker", "Lepidoptera", "ใบ", ""),
    ("hairy_caterpillar_olene_mendosa", INSECT, "หนอนบุ้งกินใบ", "Olene mendosa (Hübner)", "Lepidoptera", "ใบ", ""),
    ("hairy_caterpillar_lymantria", INSECT, "หนอนบุ้งกินใบ", "Lymantria marginata Walker", "Lepidoptera", "ใบ", ""),
    ("yellow_tussock_moth", INSECT, "หนอนบุ้งปกเหลือง", "Orgyia postica (Walker)", "Lepidoptera", "ใบ", ""),
    ("leaf_caterpillar_paracrama", INSECT, "หนอนกินใบ", "Paracrama dulcissima Walker", "Lepidoptera", "ใบ", ""),
    ("nettle_caterpillar_setora", INSECT, "หนอนร่านสี่เขา", "Setora fletcheri Holloway", "Lepidoptera", "ใบ", ""),
    ("leaf_caterpillar_tiruvaca", INSECT, "หนอนกินใบ", "Tiruvaca subcostalis Walker", "Lepidoptera", "ใบ", ""),
    ("leafroller_adoxophyes", INSECT, "หนอนม้วนใบ", "Adoxophyes privatana Walker", "Lepidoptera", "ใบ", ""),
    ("leafroller_archips", INSECT, "หนอนม้วนใบ", "Archips machlopis Meyrick", "Lepidoptera", "ใบ", ""),
    ("leafroller_homona", INSECT, "หนอนม้วนใบ", "Homona difficilis (Meyrick)", "Lepidoptera", "ใบ", ""),
    ("red_mite_oligonychus", MITE, "ไรแดงชมพู่", "Oligonychus biharensis (Hirst)", "Prostigmata", "ใบ", ""),
    ("fiji_spider_mite", MITE, "ไรแมงมุมฟิจิ", "Tetranychus fijiensis Hirst", "Prostigmata", "ใบ", ""),
]
for (id_, typ, th, sci, order, part, extra) in OCC:
    PESTS.append(pest(id_, typ, th, "", sci, order, part, "", "", "", "", [I62], V, OCC_NOTE + extra))

# ---------------------------------------------------------------- recommendations
GOV, RES, FARM = "คำแนะนำทางการของรัฐ", "งานวิจัย", "แนวปฏิบัติของชาวสวนที่ยังไม่มีงานวิจัยรองรับ"

def rec(p, a, form, rate, timing, phi, typ, notes, srcs, ver):
    return (p, a, form, rate, timing, phi, typ, notes, ";".join(srcs), ver)

W20 = "/น้ำ 20 ลิตร"
RECS = [
    # --- root and foot rot
    rec("phytophthora_root_foot_rot", "metalaxyl", "25% WP; 35% DS; 5% G",
        "พ่นทรงพุ่ม: 25% WP 30-50 กรัม" + W20 + " | ราดดินใต้ทรงพุ่ม: 25% WP หรือ 35% DS 30-50 กรัม" + W20 + " | ทาแผลหลังถาก: 25% WP 50-60 กรัม/น้ำ 1 ลิตร หรือ 35% DS 45 กรัม/น้ำ 1 ลิตร | หว่านใต้ทรงพุ่ม: 5% G 40 กรัม/ตารางเมตร",
        "เมื่อพบส่วนที่เป็นโรคหรือใบเริ่มซีดเหลือง ทาแผลทุก 7 วันจนแผลแห้ง (หน้า 6) หรือตรวจแผลหลัง 15-20 วันแล้วทาซ้ำ 3-4 ครั้งถ้ายังฉ่ำน้ำ (หน้า 14)",
        "", GOV, "FRAC 4 เสี่ยงดื้อสูง เอกสารเตือนว่าการพ่นหรือราดป้องกันต้นปกติทุก 6 เดือนหรือ 1 ปีสิ้นเปลืองและเสี่ยงเชื้อดื้อ ไม่ได้ระบุ PHI สำหรับการใช้นี้ "
        "| ขัดกันเรื่องสูตรและอัตราราดดิน: แถวนี้ใช้อัตราของกรมวิชาการเกษตร (2562) คือ 25% WP หรือ 35% DS 30-50 กรัม/น้ำ 20 ลิตร "
        "ส่วน " + O6NOTE + "คำแนะนำ GAP ทุเรียน (2546) ว่า เมทาแลกซิล 80% WP 200 กรัม/น้ำ 20 ลิตร ราดใต้ทรงพุ่ม (หน้า 7) ไม่ได้ตรวจต้นฉบับปี 2546 "
        "| " + O6NOTE + "คำแนะนำปี 2560 ว่า ทาแผล 25% WP 50-60 กรัม/น้ำ 1 ลิตร ทุก 7 วัน และราดดินหรือพ่น 25% WP 30-50 กรัม/น้ำ 20 ลิตร ตรงกับแถวนี้",
        [D62, O6], C),
    rec("phytophthora_root_foot_rot", "fosetyl_aluminium", "80% WP",
        "พ่นทรงพุ่มหรือราดดิน: 30-50 กรัม" + W20 + " (หน้า 6 และ 15) ; 30-40 กรัม" + W20 + " (หน้า 48 การจัดการเดือนมกราคม) | ทาแผลหลังถาก: 80-100 กรัม/น้ำ 1 ลิตร",
        "เมื่อพบอาการ ทาแผลทุก 7 วันจนแผลแห้ง",
        "", GOV, "ขัดกันเรื่องอัตราพ่นภายในเอกสารเดียวกัน: หน้า 6 และ 15 ให้ 30-50 กรัม หน้า 48 ให้ 30-40 กรัม/น้ำ 20 ลิตร ไม่ได้ระบุ PHI สำหรับการใช้นี้ "
        "| " + O6NOTE + "คำแนะนำปี 2560 ว่า พ่นทุก 7 วันสลับกับเมทาแลกซิล 30-50 กรัม/น้ำ 20 ลิตร ทาแผล 80-100 กรัม/น้ำ 1 ลิตร ตรงกับหน้า 6 และ 15",
        [D62, O6], C),
    rec("phytophthora_root_foot_rot", "phosphonic_acid", "40% SL",
        "ผสมน้ำสะอาด 1:1 ฉีดเข้าลำต้น 20 มิลลิลิตร/ต้น (หน้า 6) ; ผสมน้ำ 1:1 ใส่กระบอกฉีดยา 50 ซีซี ต้นอายุ 7-8 ปีใช้ประมาณ 1 กระบอก ต้นอายุ 10 ปีขึ้นไปเส้นรอบวงประมาณ 65 เซนติเมตรใช้ 3-4 กระบอก/ต้น (หน้า 14-15)"
        " | พ่นทรงพุ่มเมื่อเชื้อทำลายใบ (ใบช้ำดำคล้ายน้ำร้อนลวก): 50 มิลลิลิตร/น้ำ 20 ลิตร ไม่ระบุความเข้มข้น [" + O6 + "]",
        "เมื่อใบเริ่มซีดเหลืองหรือโรครุนแรง ฉีดบริเวณตรงข้ามแผลหรือเนื้อไม้ดีใกล้แผล ช่วงเช้า ต้นที่โทรมทิ้งใบเกิน 50% ฉีดทุก 1-2 เดือนจนฟื้น ; กรณีพบโรคเบื้องต้น ฉีด 20 มิลลิลิตร/ต้น ทุก 30 วัน [" + O6 + " อ้างคำแนะนำปี 2560]",
        "", GOV, "ขัดกันเรื่องปริมาณฉีดต่อต้นภายในเอกสาร 2562: หน้า 6 ให้ 20 มิลลิลิตร/ต้น (สารผสมน้ำแล้ว) หน้า 14-15 ให้ตามขนาดต้น 1 ถึง 3-4 กระบอก 50 ซีซี (50-200 ซีซี) สวพ.6 (2565) ให้ 20 มิลลิลิตร/ต้นทุก 30 วัน ตรงกับหน้า 6 "
        "เจาะลำต้นสูงจากดิน 1-2 ฟุต ลึก 4-5 เซนติเมตร อัดช้า ๆ ให้หมดใน 10-20 นาที แล้วอุดรูด้วยปูนแดง อัตราพ่นใบมาจาก " + O6NOTE + "คำแนะนำ GAP (2546) และปี 2560 ไม่ได้ตรวจต้นฉบับ",
        [D62, O6], C),
    rec("phytophthora_root_foot_rot", "copper_oxychloride", "85% WP",
        "ทาแผลหลังถากส่วนเป็นโรคออกจนถึงเนื้อไม้ดี: 45-60 กรัม/น้ำ 1 ลิตร",
        "เมื่อพบอาการโรคไม่มาก ใช้ทาแผลเพื่อป้องกันเชื้อโรคอื่นเข้าทำลายภายหลัง (ใช้ปูนแดงแทนได้)",
        "", GOV, "FRAC M 01 ออกฤทธิ์หลายตำแหน่ง", [D62], V),
    rec("phytophthora_root_foot_rot", "metalaxyl+mancozeb", "65% WP",
        "ทาแผลหลังถากหรือขูดผิวเปลือกส่วนที่เป็นโรคออก: 100 กรัม/น้ำ 1 ลิตร",
        "กรณีโรคเข้าทำลายรุนแรง ทาทุก 7 วันจนกว่าแผลจะแห้ง ร่วมกับราดดินด้วยฟอสอีทิล-อะลูมิเนียมหรือเมทาแลกซิลและฉีดกรดฟอสโฟนิกเข้าลำต้น",
        "", GOV, O6NOTE + "คำแนะนำปี 2560 ของศูนย์วิจัยพืชสวนจันทบุรีและสำนักวิจัยพัฒนาการอารักขาพืช (อ้างศูนย์วิจัยพืชสวนจันทบุรี 2558 และพรพิมล 2560) ไม่ได้ตรวจต้นฉบับ "
        "เอกสารไม่ได้แยกสัดส่วนสารแต่ละตัวในสูตร 65% WP สารผสม FRAC 4 + M 03 นับเป็นการใช้ทั้งสองกลุ่ม FRAC 4 เสี่ยงดื้อสูง แมนโคเซบระวังตลาดส่งออก",
        [O6], V),
    rec("phytophthora_root_foot_rot", "trichoderma_spp", "เชื้อสดขยายบนข้าวสุก หรือสูตรผสม",
        "สูตรผสมเชื้อ:รำข้าว:ปุ๋ยคอก 1:4:10 โดยน้ำหนัก โรย 50 กรัม/ตารางเมตร (หน้า 6) | เชื้อสด 1 กิโลกรัม + รำข้าว 5 กิโลกรัม + ปุ๋ยหมัก 40 กิโลกรัม โรยใต้ทรงพุ่ม ต้นอายุ 1-5 ปี 2-3 กิโลกรัม/ต้น ต้นอายุมากกว่า 5 ปี 5 กิโลกรัม/ต้น หรือรองก้นหลุม 50-100 กรัม/ตารางเมตร (หน้า 13-14)",
        "โรยใต้ทรงพุ่มบริเวณที่มีรากฝอยหรือรองก้นหลุมก่อนปลูก ปีละ 1-2 ครั้ง กลบทับด้วยเศษซากพืช",
        "", GOV, "ชีวภัณฑ์ ไม่ผสมกับสารเคมีในถังเดียวกัน", [D62], V),
    rec("phytophthora_root_foot_rot", "bacillus_subtilis", "ชนิดผง",
        "100-150 กรัม/น้ำ 1 ลิตร ทาบนแผลเน่า",
        "ถากเปลือกบริเวณแผลออกบาง ๆ ก่อนทา",
        "", GOV, "ชีวภัณฑ์ เอกสารระบุว่าเห็นผลช้ากว่าสารเคมี", [D62], V),
    rec("phytophthora_root_foot_rot", "luminous_mushroom", "ก้อนเชื้อ",
        "40 กรัม/ต้น รองก้นหลุมก่อนปลูก",
        "สำหรับต้นปลูกใหม่ในพื้นที่ที่มีโรคระบาด",
        "", GOV, "เอกสารไม่ได้ระบุชื่อวิทยาศาสตร์ของเห็ด", [D62], V),
    # --- fruit rot
    rec("phytophthora_fruit_rot", "metalaxyl", "25% WP",
        "30-50 กรัม" + W20,
        "เมื่อพบผลเน่า พ่นให้ทั่วทรงพุ่ม 1-2 ครั้ง ทุก 7-10 วัน",
        "20", GOV, "PHI ในเอกสารเดียวกันมีสองค่า: หยุดพ่นก่อนเก็บเกี่ยวอย่างน้อย 15 วัน (หน้า 11) และพ่นครั้งสุดท้ายก่อนเก็บผลไม่น้อยกว่า 20 วัน (หน้า 15) ช่อง PHI ใส่ค่าที่ยาวกว่า ต้องตรวจกับฉลาก FRAC 4 เสี่ยงดื้อสูง | " + O6NOTE + "คำแนะนำ GAP (2546) ว่าต้องหยุดใช้สารเคมีก่อนเก็บเกี่ยวอย่างน้อย 30 วัน แต่ข้อความนั้นแนะนำฟอสอีทิล-อะลูมิเนียมและกรดฟอสโฟนิก ไม่ได้กล่าวถึงเมทาแลกซิล จึงไม่ได้เปลี่ยนช่อง PHI ของแถวนี้",
        [D62, O6], C),
    rec("phytophthora_fruit_rot", "fosetyl_aluminium", "80% WP",
        "30-50 กรัม" + W20 + " [" + D62 + "] ; 50-80 กรัม" + W20 + " [" + O6 + "]",
        "เมื่อพบผลเน่า ตัดผลเป็นโรคไปทำลายแล้วพ่นให้ทั่วทรงพุ่ม 1-2 ครั้ง ทุก 7-10 วัน",
        "30", GOV, "ขัดกันสองเรื่อง (1) PHI มีสามค่า: กรมวิชาการเกษตร (2562) หยุดพ่นก่อนเก็บเกี่ยวอย่างน้อย 15 วัน (หน้า 11) และไม่น้อยกว่า 20 วัน (หน้า 15) ; "
        + O6NOTE + "คำแนะนำ GAP ทุเรียน (2546) ว่าต้องหยุดใช้สารเคมีก่อนเก็บเกี่ยวอย่างน้อย 30 วัน (หน้า 8) ช่อง PHI ใส่ค่าที่ยาวที่สุดตามหลักเดียวกับแถวอื่น "
        "(2) อัตรา: เอกสาร 2562 ให้ 30-50 กรัม สวพ.6 ให้ 50-80 กรัม/น้ำ 20 ลิตร ไม่ได้ตรวจต้นฉบับปี 2546 ต้องตรวจกับฉลาก",
        [D62, O6], C),
    rec("phytophthora_fruit_rot", "phosphonic_acid", "ไม่ระบุความเข้มข้น",
        "50 มิลลิลิตร" + W20,
        "ตัดและเผาทำลายผลที่เป็นโรค แล้วพ่นให้ทั่วต้น 1-2 ครั้ง ช่วงระยะออกดอกถึงก่อนเก็บเกี่ยว",
        "30", GOV, O6NOTE + "คำแนะนำ GAP ทุเรียน (2546) หน้า 8: ต้องหยุดใช้สารเคมีก่อนเก็บเกี่ยวอย่างน้อย 30 วัน ไม่ได้ตรวจต้นฉบับปี 2546 "
        "เอกสารโรคทุเรียน (2562) แนะนำกรดฟอสโฟนิกเฉพาะฉีดเข้าลำต้นสำหรับโรครากเน่าและโคนเน่า ไม่ได้แนะนำพ่นสำหรับผลเน่า FRAC P 07",
        [O6], V),
    rec("phytophthora_fruit_rot", "metalaxyl+mancozeb", "ไม่ระบุ",
        "",
        "เมื่อพบผลเป็นจุดเน่าช่วงผลใกล้แก่ พ่นทั่วต้น 1-2 ครั้ง",
        "", GOV, "เอกสารระบุชื่อสารผสมโดยไม่ให้ความเข้มข้น อัตรา และ PHI ให้ใช้ตามอัตราบนฉลาก",
        [O8], V),
    # --- rhizoctonia leaf blight
    rec("rhizoctonia_leaf_blight", "hexaconazole", "5% SC",
        "20 กรัม" + W20,
        "เมื่อพบการระบาด พ่นที่ใบให้ทั่วทั้งต้น ทุก 7-10 วัน",
        "", GOV, "หน่วยตามต้นฉบับคือกรัมแม้เป็นสูตร SC ชนิดน้ำ ควรตรวจกับฉลาก FRAC 3", [D62], V),
    rec("rhizoctonia_leaf_blight", "copper_oxychloride", "85% WP",
        "30-50 กรัม" + W20,
        "เมื่อพบการระบาด พ่นที่ใบให้ทั่วทั้งต้น ทุก 7-10 วัน",
        "", GOV, "FRAC M 01 เอกสาร สวพ.8 แนะนำสารนี้เช่นกันโดยไม่ระบุอัตรา", [D62, O8], V),
    rec("rhizoctonia_leaf_blight", "copper_hydroxide", "77% WP",
        "20 กรัม" + W20,
        "เมื่อพบการระบาด พ่นที่ใบให้ทั่วทั้งต้น ทุก 7-10 วัน",
        "", GOV, "FRAC M 01", [D62], V),
    rec("rhizoctonia_leaf_blight", "cuprous_oxide", "86.2% WG",
        "10-20 กรัม" + W20,
        "เมื่อพบการระบาด พ่นที่ใบให้ทั่วทั้งต้น ทุก 7-10 วัน",
        "", GOV, "FRAC M 01", [D62], V),
    rec("rhizoctonia_leaf_blight", "flutriafol", "ไม่ระบุ", "", "", "", GOV,
        "มีชื่อในตารางกลุ่มสารป้องกันกำจัดโรคพืชในทุเรียน (หน้า 44) โดยไม่ระบุสูตรและอัตรา ให้ใช้ตามอัตราบนฉลาก FRAC 3", [D62], V),
    rec("rhizoctonia_leaf_blight", "tebuconazole+trifloxystrobin", "ไม่ระบุ", "", "", "", GOV,
        "มีชื่อในตารางกลุ่มสารป้องกันกำจัดโรคพืชในทุเรียน (หน้า 44) โดยไม่ระบุสูตรและอัตรา ให้ใช้ตามอัตราบนฉลาก สารผสม FRAC 3 + 11 นับเป็นการใช้ทั้งสองกลุ่ม", [D62], V),
    rec("rhizoctonia_leaf_blight", "penthiopyrad", "ไม่ระบุ", "", "", "", GOV,
        "มีชื่อในตารางกลุ่มสารป้องกันกำจัดโรคพืชในทุเรียน (หน้า 44) โดยไม่ระบุสูตรและอัตรา ให้ใช้ตามอัตราบนฉลาก FRAC 7", [D62], V),
    rec("rhizoctonia_leaf_blight", "carbendazim", "ไม่ระบุ", "", "ช่วงแตกใบอ่อนเมื่อพบโรค หลังตัดกิ่งเป็นโรคออก", "", GOV,
        "เอกสารระบุชื่อสารโดยไม่ให้อัตรา ให้ใช้ตามอัตราบนฉลาก FRAC 1 เสี่ยงดื้อสูง ระวังตลาดส่งออก", [O8], V),
    rec("rhizoctonia_leaf_blight", "mancozeb", "ไม่ระบุ", "", "ช่วงแตกใบอ่อนเมื่อพบโรค หลังตัดกิ่งเป็นโรคออก", "", GOV,
        "เอกสารระบุชื่อสารโดยไม่ให้อัตรา ให้ใช้ตามอัตราบนฉลาก FRAC M 03 ระวังตลาดส่งออก", [O8], V),
    # --- pink disease
    rec("pink_disease", "copper_oxychloride", "85% WP; 62% WP",
        "ทาแผลที่ตัดหรือถาก: 85% WP ผสมน้ำข้น ๆ | พ่นกิ่งและลำต้น: 85% WP 30-50 กรัม" + W20 + " หรือ 62% WP 50 กรัม" + W20,
        "เมื่อพบอาการที่กิ่ง หลังตัดหรือถากส่วนเป็นโรค แปลงที่เคยระบาดรุนแรงให้พ่นป้องกันตามกิ่งในทรงพุ่มช่วงฤดูฝน",
        "", GOV, "FRAC M 01", [D62], V),
    rec("pink_disease", "carbendazim", "50% WP",
        "10 กรัม" + W20,
        "พ่นให้ทั่วต้นโดยเฉพาะกิ่งและลำต้นหลังตัดหรือถากส่วนเป็นโรค",
        "", GOV, "FRAC 1 เสี่ยงดื้อสูง ระวังตลาดส่งออก", [D62], V),
    rec("pink_disease", "benomyl", "ไม่ระบุ", "", "แหล่งปลูกที่พบโรคระบาดเป็นประจำ", "", GOV,
        "เอกสารระบุชื่อสารโดยไม่ให้อัตรา ให้ใช้ตามอัตราบนฉลาก FRAC 1 เสี่ยงดื้อสูง ระวังตลาดส่งออก", [O8], V),
    rec("pink_disease", "tebuconazole", "43% SC", "", "", "", GOV,
        "มีชื่อในตารางที่ 1 (หน้า 69) ใต้โรคราสีชมพู แต่เนื้อหาบทโรคราสีชมพูไม่ได้ให้อัตรา (อัตรา 30 มิลลิลิตร/น้ำ 20 ลิตร ในเอกสารเดียวกันเป็นของเชื้อรากลุ่ม Nectriaceae ดู fusarium_dieback) ให้ใช้ตามอัตราบนฉลาก FRAC 3", [D62], V),
    # --- phomopsis leaf spot
    rec("phomopsis_leaf_spot", "carbendazim", "50% WP", "", "", "", GOV,
        "มีชื่อในตารางที่ 1 (หน้า 69) เท่านั้น เอกสารไม่ได้ให้อัตราและช่วงเวลา ให้ใช้ตามอัตราบนฉลาก เนื้อหาบทโรคแนะนำเฉพาะวิธีเขตกรรม FRAC 1 เสี่ยงดื้อสูง ระวังตลาดส่งออก", [D62], V),
    rec("phomopsis_leaf_spot", "benomyl", "50% WP", "", "", "", GOV,
        "มีชื่อในตารางที่ 1 (หน้า 69) เท่านั้น เอกสารไม่ได้ให้อัตราและช่วงเวลา ให้ใช้ตามอัตราบนฉลาก FRAC 1 กลุ่มเดียวกับคาร์เบนดาซิม สลับกันไม่ถือเป็นการหมุนเวียนกลุ่ม ระวังตลาดส่งออก", [D62], V),
    # --- powdery mildew
    rec("powdery_mildew", "pyrazophos", "29.4% W/V EC (เนื้อหาหน้า 22 และปฏิทินรายเดือน) ; 25.4% W/V EC (ตารางที่ 1 หน้า 69)",
        "10 มิลลิลิตร" + W20,
        "เมื่อเริ่มพบการระบาด ช่วงอากาศแห้งแล้งและเย็น",
        "", GOV, "ขัดกันเรื่องความเข้มข้นของสูตรภายในเอกสารเดียวกัน: เนื้อหาพิมพ์ 29.4% W/V EC ส่วนตารางที่ 1 พิมพ์ 25.4% W/V EC อัตรา 10 มิลลิลิตรให้ไว้กับ 29.4% FRAC 6 ไม่ได้ระบุ PHI ทั้งที่ใช้ระยะผล ต้องตรวจกับฉลากและตรวจว่ายังมีผลิตภัณฑ์ขึ้นทะเบียน", [D62], C),
    rec("powdery_mildew", "sulfur", "กำมะถันผงชนิดละลายน้ำ (wettable sulfur)", "", "", "", GOV,
        "เอกสารระบุชื่อสารโดยไม่ให้อัตรา ให้ใช้ตามอัตราบนฉลาก FRAC M 02", [O8], V),
    rec("powdery_mildew", "benomyl", "ไม่ระบุ", "", "", "", GOV,
        "เอกสารระบุชื่อสารโดยไม่ให้อัตรา ให้ใช้ตามอัตราบนฉลาก FRAC 1 เสี่ยงดื้อสูง ระวังตลาดส่งออก", [O8], V),
    # --- anthracnose
    rec("anthracnose", "azoxystrobin", "25% SC",
        "10 มิลลิลิตร" + W20,
        "แหล่งที่ระบาดประจำ พ่นระยะแตกใบอ่อน ทั่วต้น ทุก 7-10 วัน 1-2 ครั้ง หรือเมื่อพบอาการ",
        "", GOV, "FRAC 11 เสี่ยงดื้อสูง ควรสลับกับแมนโคเซบ (M 03)", [D62], V),
    rec("anthracnose", "mancozeb", "80% WP",
        "50 กรัม" + W20,
        "แหล่งที่ระบาดประจำ พ่นระยะแตกใบอ่อน ทั่วต้น ทุก 7-10 วัน 1-2 ครั้ง หรือเมื่อพบอาการ",
        "", GOV, "FRAC M 03 ระวังตลาดส่งออก", [D62], V),
    rec("anthracnose", "prochloraz", "45% EC",
        "15 มิลลิลิตร" + W20,
        "แหล่งที่ระบาดประจำ พ่นระยะแตกใบอ่อน ทั่วต้น ทุก 7-10 วัน 1-2 ครั้ง หรือเมื่อพบอาการ",
        "", GOV, "FRAC 3", [D62], V),
    rec("anthracnose", "benomyl", "50% WP",
        "10 กรัม" + W20,
        "แหล่งที่ระบาดประจำ พ่นระยะแตกใบอ่อน ทั่วต้น ทุก 7-10 วัน 1-2 ครั้ง หรือเมื่อพบอาการ",
        "", GOV, "FRAC 1 เสี่ยงดื้อสูง ระวังตลาดส่งออก " + O6NOTE + "คำแนะนำ GAP (2546) ให้อัตราเดียวกันสำหรับระยะออกดอก", [D62, O8, O6], V),
    rec("anthracnose", "carbendazim", "ไม่ระบุ", "", "ช่วงแตกใบอ่อนในแหล่งที่พบโรคเสมอ", "", GOV,
        "เอกสาร สวพ.8 ระบุชื่อสารโดยไม่ให้อัตรา ให้ใช้ตามอัตราบนฉลาก (ตารางที่ 1 หน้า 69 ของเอกสารโรคทุเรียน 2562 ระบุคาร์เบนดาซิมไว้ใต้โรคใบจุดจากเชื้อ Phomopsis durionis ไม่ใช่แอนแทรคโนส ดูรายการ phomopsis_leaf_spot) FRAC 1 เสี่ยงดื้อสูง ระวังตลาดส่งออก", [O8], V),
    rec("anthracnose", "copper_oxychloride", "85% WP [" + O6 + "] ; ไม่ระบุ [" + O8 + "]", "50 กรัม" + W20 + " [" + O6 + "]",
        "ช่วงแตกใบอ่อนในแหล่งที่พบโรคเสมอ [" + O8 + "] ; ระยะออกดอก เมื่อดอกถูกทำลายตั้งแต่ 20% ของดอกทั้งต้น [" + O6 + "]", "", GOV,
        "เอกสาร สวพ.8 ระบุชื่อสารโดยไม่ให้อัตรา อัตรา 50 กรัมมาจาก " + O6NOTE + "คำแนะนำ GAP ทุเรียน (2546) ไม่ได้ตรวจต้นฉบับ FRAC M 01 ทองแดงเสี่ยงทำให้ดอกไหม้ ดูข้อควรระวังในตารางสาร", [O8, O6], V),
    # --- algal leaf spot
    rec("algal_leaf_spot", "copper_oxychloride", "85% WP",
        "50 กรัม" + W20,
        "เมื่อโรคยังระบาดหลังตัดส่วนเป็นโรค และพ่นทั่วต้นหลังตัดแต่งกิ่งหลังเก็บเกี่ยว",
        "", GOV, "FRAC M 01", [D62], V),
    # --- sooty mold
    rec("sooty_mold", "copper_oxychloride", "ไม่ระบุ", "", "", "", GOV,
        "เอกสาร สวพ.8 ระบุชื่อสารโดยไม่ให้อัตรา เอกสารโรคทุเรียน (2562) ไม่แนะนำสารป้องกันกำจัดโรคพืช แต่ให้ล้างคราบด้วยน้ำและควบคุมแมลงปากดูด FRAC M 01", [O8], V),
    # --- fusarium dieback / Nectriaceae on branches
    rec("fusarium_dieback", "copper_oxychloride", "85% WP",
        "30-50 กรัม" + W20,
        "เมื่อพบเชื้อรากลุ่ม Nectriaceae คลุมกิ่งจำนวนมาก พ่นบริเวณกิ่งและลำต้น แล้วถากเปลือกบริเวณนั้นออก",
        "", GOV, "FRAC M 01 หากถากแล้วพบเนื้อไม้สีน้ำตาลแบบโรครากเน่าและโคนเน่า ให้ทาแผลตามคำแนะนำของ phytophthora_root_foot_rot", [D62], V),
    rec("fusarium_dieback", "tebuconazole", "43% SC",
        "30 มิลลิลิตร" + W20,
        "เมื่อพบเชื้อรากลุ่ม Nectriaceae คลุมกิ่งจำนวนมาก พ่นบริเวณกิ่งและลำต้น",
        "", GOV, "FRAC 3", [D62], V),
    rec("fusarium_dieback", "carbendazim", "ไม่ระบุ", "", "", "", RES,
        "ผลทดสอบในห้องปฏิบัติการ: ยับยั้งการเจริญของเส้นใย Fusarium solani ได้ดีที่สุดในสาร 4 ชนิดที่ทดสอบ ยังไม่มีผลทดสอบในแปลงและไม่มีอัตราแนะนำ อ่านเฉพาะบทคัดย่อ FRAC 1 เสี่ยงดื้อสูง ระวังตลาดส่งออก", [K64], V),
    rec("fusarium_dieback", "pyraclostrobin", "ไม่ระบุ", "", "", "", RES,
        "ผลทดสอบในห้องปฏิบัติการ: ยับยั้งการเจริญของเส้นใย Fusarium solani ได้ดีรองจากคาร์เบนดาซิม ยังไม่มีผลทดสอบในแปลงและไม่มีอัตราแนะนำ อ่านเฉพาะบทคัดย่อ FRAC 11 เสี่ยงดื้อสูง", [K64], V),
    # --- durian seed borer
    rec("durian_seed_borer", "carbaryl", "85% WP",
        "50 กรัม" + W20 + " [" + I62 + "] ; 60 กรัม" + W20 + " [" + S66 + "]",
        "พ่นทันทีเมื่อพบผีเสื้อในกับดักแสงไฟ [2566] ; พ่นห่างกันครั้งละ 1 สัปดาห์ เริ่มเมื่อผลอายุ 6 สัปดาห์ [2562]",
        "7", GOV, "ขัดกันเรื่องอัตรา: เอกสารปี 2562 ให้ 50 กรัม/น้ำ 20 ลิตร (ข้อ 5 พิมพ์หน่วยเป็นมิลลิลิตรในหนึ่งแห่ง) เอกสารปี 2566 ให้ 60 กรัม/น้ำ 20 ลิตร และช่วงเวลาต่างกัน (2562 เริ่มพ่นเมื่อผลอายุ 6 สัปดาห์ทุกสัปดาห์ 2566 พ่นเมื่อพบผีเสื้อในกับดักแสงไฟ) PHI 7 วันจากเอกสารปี 2566 IRAC 1A",
        [I62, S66], C),
    rec("durian_seed_borer", "lambda_cyhalothrin", "2.5% CS [" + I62 + "] ; 2.5% EC [" + S66 + "]",
        "20 มิลลิลิตร" + W20,
        "เมื่อพบตัวเต็มวัยเริ่มระบาด พ่นห่างกันครั้งละ 1 สัปดาห์ เริ่มเมื่อผลอายุ 6 สัปดาห์ [2562]",
        "", GOV, "ชนิดสูตรต่างกันระหว่างเอกสาร (CS กับ EC) อัตราเท่ากัน เอกสารปี 2566 ไม่ระบุ PHI ในแถวนี้ แต่ระบุงดพ่น 7 วันสำหรับสารเดียวกัน 2.5% EC 20 มล. ในแถวหนอนเจาะผล (yellow_peach_moth) ไม่ได้นำมาใส่ช่อง PHI เพราะเอกสารไม่ได้ระบุกับศัตรูนี้ IRAC 3A",
        [I62, S66], C),
    rec("durian_seed_borer", "deltamethrin", "3% EC",
        "15 มิลลิลิตร" + W20,
        "เมื่อพบตัวเต็มวัยเริ่มระบาด พ่นห่างกันครั้งละ 1 สัปดาห์ เริ่มเมื่อผลอายุ 6 สัปดาห์ [2562]",
        "7", GOV, "PHI 7 วันจากเอกสารปี 2566 IRAC 3A ไม่ควรสลับกับไพรีทรอยด์ตัวอื่นเพราะกลุ่มเดียวกัน",
        [I62, S66], V),
    rec("durian_seed_borer", "beta_cyfluthrin", "2.5% EC",
        "20 มิลลิลิตร" + W20,
        "เมื่อพบตัวเต็มวัยเริ่มระบาด พ่นห่างกันครั้งละ 1 สัปดาห์ เริ่มเมื่อผลอายุ 6 สัปดาห์",
        "", GOV, "มีเฉพาะในเอกสารปี 2562 ไม่อยู่ในเอกสารปี 2566 ไม่ได้ระบุ PHI IRAC 3A",
        [I62], V),
    rec("durian_seed_borer", "diazinon", "60% EC",
        "40 มิลลิลิตร" + W20,
        "แหล่งที่ระบาดประจำ พ่นหลังจากทุเรียนติดผล 1 เดือน แหล่งที่ไม่เคยระบาดให้สำรวจด้วยกับดักแสงไฟและพ่นเมื่อพบผีเสื้อ",
        "14", GOV, "PHI 14 วันจากเอกสารปี 2566 IRAC 1B ข้อความวิธีการใช้ในตารางต้นฉบับต่อเนื่องข้ามแถว จึงอ่านรวมกับแถวคาร์บาริล",
        [S66, I62], V),
    rec("durian_seed_borer", "malathion", "83% EC",
        "40 มิลลิลิตร" + W20 + " สำหรับแช่เมล็ด",
        "แช่เมล็ดพันธุ์ก่อนขนย้ายเข้าแหล่งปลูก ไม่ใช่การพ่นบนต้น (ใช้คาร์บาริล 85% WP 50 กรัม" + W20 + " แทนได้)",
        "", GOV, "IRAC 1B", [I62], V),
    # --- durian psyllid
    rec("durian_psyllid", "thiamethoxam", "25% WG",
        "8 กรัม" + W20,
        "เมื่อสำรวจพบในช่วงแตกยอดอ่อน สำรวจ 10-25% ของต้นทั้งหมด ต้นละ 5 ยอด พ่น 2 ครั้ง ห่างกัน 14 วัน [2566] ; พ่นทุก 7-10 วันช่วงแตกใบอ่อน [2562]",
        "", GOV, "IRAC 4A", [I62, S66], V),
    rec("durian_psyllid", "thiamethoxam+lambda_cyhalothrin", "14.1%/10.6% ZC",
        "30 มิลลิลิตร" + W20,
        "เมื่อสำรวจพบในช่วงแตกยอดอ่อน พ่น 2 ครั้ง ห่างกัน 14 วัน [2566] ; พ่นทุก 7-10 วันช่วงแตกใบอ่อน [2562]",
        "", GOV, "สารผสม IRAC 4A + 3A นับเป็นการใช้ทั้งสองกลุ่ม", [I62, S66], V),
    rec("durian_psyllid", "imidacloprid", "70% WG",
        "5 กรัม" + W20,
        "เมื่อสำรวจพบในช่วงแตกยอดอ่อน พ่น 2 ครั้ง ห่างกัน 14 วัน [2566] ; พ่นทุก 7-10 วันช่วงแตกใบอ่อน [2562]",
        "", GOV, "IRAC 4A มีพิษร้ายแรงต่อผึ้ง", [I62, S66], V),
    rec("durian_psyllid", "dinotefuran", "10% WP",
        "15 กรัม" + W20,
        "เมื่อสำรวจพบในช่วงแตกยอดอ่อน พ่น 2 ครั้ง ห่างกัน 14 วัน [2566] ; พ่นทุก 7-10 วันช่วงแตกใบอ่อน [2562]",
        "", GOV, "IRAC 4A มีพิษร้ายแรงต่อผึ้ง", [I62, S66], V),
    rec("durian_psyllid", "lambda_cyhalothrin", "2.5% EC [" + I62 + "; " + D62 + "] ; 5% EC [" + O8 + "]",
        "10 มิลลิลิตร" + W20,
        "เมื่อระบาดมาก พ่นทุก 7-10 วันช่วงแตกใบอ่อน",
        "", GOV, "ความเข้มข้นของสูตรต่างกันระหว่างเอกสาร (2.5% EC กับ 5% EC) ที่อัตรา 10 มิลลิลิตรเท่ากัน เอกสารปี 2566 ไม่มีสารเดี่ยวนี้สำหรับเพลี้ยไก่แจ้ PHI: เอกสารปี 2566 ระบุงดพ่น 7 วันเฉพาะแถวหนอนเจาะผล (2.5% EC 20 มล.) ไม่ได้นำมาใส่แถวนี้ IRAC 3A",
        [I62, D62, O8], C),
    rec("durian_psyllid", "carbaryl", "85% WP",
        "10 กรัม" + W20,
        "เมื่อระบาดมาก พ่นทุก 7-10 วันช่วงแตกใบอ่อน",
        "", GOV, "เอกสารปี 2566 ไม่มีสารนี้สำหรับเพลี้ยไก่แจ้ PHI: เอกสารปี 2566 ระบุงดพ่น 7 วันสำหรับคาร์บาริล 85% WP 60 กรัม เฉพาะแถวหนอนเจาะเมล็ด ไม่ได้นำมาใส่แถวนี้ IRAC 1A", [I62, D62, O8], V),
    rec("durian_psyllid", "carbosulfan", "20% EC",
        "50 มิลลิลิตร" + W20,
        "เมื่อระบาดมาก พ่นทุก 7-10 วันช่วงแตกใบอ่อน",
        "", GOV, "อัตราจากเอกสาร สวพ.8 เอกสารปี 2562 มีชื่อสารในตารางที่ 3 โดยไม่ให้อัตรา เอกสารปี 2566 ไม่มีสารนี้ IRAC 1A", [O8, I62], V),
    # --- fruit borer
    rec("yellow_peach_moth", "lambda_cyhalothrin", "5% EC [" + I62 + " หน้า 22; " + O8 + "] ; 2.5% EC [" + S66 + "; " + I62 + " ตารางที่ 3]",
        "20 มิลลิลิตร" + W20,
        "แหล่งที่ระบาด พ่นหลังติดผล 1 เดือน 3-4 ครั้ง ทุก 20 วัน [2566] ; พ่นเฉพาะส่วนผลที่พบการทำลาย [2562]",
        "7", GOV, "ความเข้มข้นของสูตรต่างกันระหว่างเอกสาร (5% EC กับ 2.5% EC) ที่อัตรา 20 มิลลิลิตรเท่ากัน PHI 7 วันจากเอกสารปี 2566 IRAC 3A",
        [I62, S66, O8], C),
    rec("yellow_peach_moth", "carbosulfan", "20% EC",
        "50 มิลลิลิตร" + W20,
        "พ่นเฉพาะส่วนผลที่พบการทำลาย",
        "", GOV, "อัตราจากเอกสาร สวพ.8 เอกสารปี 2562 มีชื่อสารในตารางที่ 3 โดยไม่ให้อัตรา เอกสารปี 2566 ไม่มีสารนี้ ไม่ได้ระบุ PHI ทั้งที่ใช้ระยะผล IRAC 1A", [O8, I62], V),
    # --- mealybugs
    rec("mealybugs", "petroleum_oil", "white oil ไม่ระบุความเข้มข้น",
        "20 มิลลิลิตร" + W20,
        "เมื่อพบเพลี้ยแป้งปริมาณน้อยบนผล",
        "", GOV, "IRAC UNM", [I62, O8], V),
    rec("mealybugs", "carbaryl", "85% WP",
        "พ่นเฉพาะต้นที่พบ: 50 กรัม" + W20 + " | ชุบผ้าพันกิ่งกันมด: 10 กรัม" + W20,
        "เมื่อพบการระบาด พ่นเฉพาะต้นที่พบเพลี้ยแป้งทำลาย",
        "", GOV, "อัตราพ่น 50 กรัมจากเอกสารโรคทุเรียน (2562) หน้า 31 และเอกสาร สวพ.8 ไม่ได้ระบุ PHI ทั้งที่ใช้ระยะผล เอกสารปี 2566 ระบุงดพ่น 7 วันสำหรับคาร์บาริล 85% WP เฉพาะแถวหนอนเจาะเมล็ด ไม่ได้นำมาใส่แถวนี้ IRAC 1A", [D62, O8, I62], V),
    rec("mealybugs", "malathion", "83% EC",
        "20 มิลลิลิตร" + W20,
        "ชุบผ้าพันไว้ตามกิ่งหรือพ่นที่โคนต้นเพื่อกันมดคาบเพลี้ยแป้ง",
        "", GOV, "ใช้ควบคุมมด ไม่ใช่พ่นทั่วทรงพุ่ม IRAC 1B", [I62, D62], V),
    # --- chili thrips
    rec("chili_thrips", "imidacloprid", "10% SL",
        "10 มิลลิลิตร" + W20,
        "สำรวจระยะแตกใบอ่อน ดอก และผลอ่อน พ่นเมื่อพบเพลี้ยไฟเฉลี่ยมากกว่า 1 ตัวต่อยอด ช่อ หรือผล",
        "", GOV, "IRAC 4A มีพิษร้ายแรงต่อผึ้ง เลี่ยงช่วงดอกบาน ไม่ใช้สารชนิดเดียวซ้ำติดต่อกัน", [S66, I62], V),
    rec("chili_thrips", "fipronil", "5% SC",
        "10 มิลลิลิตร" + W20,
        "สำรวจระยะแตกใบอ่อน ดอก และผลอ่อน พ่นเมื่อพบเพลี้ยไฟเฉลี่ยมากกว่า 1 ตัวต่อยอด ช่อ หรือผล",
        "", GOV, "IRAC 2B ไม่ใช้สารชนิดเดียวซ้ำติดต่อกัน", [S66, I62], V),
    rec("chili_thrips", "carbosulfan", "20% EC",
        "40 มิลลิลิตร" + W20,
        "เมื่อพบเพลี้ยไฟระบาดรุนแรง",
        "", GOV, "อัตราจากเอกสาร สวพ.8 เอกสารปี 2562 มีชื่อสารในตารางที่ 3 โดยไม่ให้อัตรา เอกสารปี 2566 ไม่มีสารนี้ IRAC 1A", [O8, I62], V),
    # --- longhorn borer
    rec("durian_longhorn_borer", "thiamethoxam+lambda_cyhalothrin", "14.1%/10.6% ZC",
        "40 มิลลิลิตร" + W20,
        "แหล่งที่ระบาดรุนแรง พ่นให้โชกเฉพาะลำต้นจากโคนถึงยอดและกิ่งขนาดใหญ่ 2 ครั้ง ห่างกัน 2 สัปดาห์",
        "", GOV, "สารผสม IRAC 4A + 3A นับเป็นการใช้ทั้งสองกลุ่ม", [S66, I62], V),
    rec("durian_longhorn_borer", "clothianidin", "16% SG",
        "20 กรัม" + W20,
        "แหล่งที่ระบาดรุนแรง พ่นให้โชกเฉพาะลำต้นและกิ่งขนาดใหญ่",
        "7", GOV, "PHI 7 วันจากเอกสารปี 2566 IRAC 4A มีพิษร้ายแรงต่อผึ้ง", [S66, I62], V),
    rec("durian_longhorn_borer", "imidacloprid", "10% SL",
        "30 มิลลิลิตร" + W20,
        "แหล่งที่ระบาดรุนแรง พ่นให้โชกเฉพาะลำต้นและกิ่งขนาดใหญ่",
        "", GOV, "IRAC 4A มีพิษร้ายแรงต่อผึ้ง", [S66, I62], V),
    rec("durian_longhorn_borer", "acetamiprid", "20% SP",
        "50 กรัม" + W20 + " [" + I62 + "] ; 30 กรัม" + W20 + " [" + S66 + "]",
        "แหล่งที่ระบาดรุนแรง พ่นให้โชกเฉพาะลำต้นและกิ่งขนาดใหญ่",
        "", GOV, "อัตราต่างกันระหว่างเอกสารปี 2562 (50 กรัม) และปี 2566 (30 กรัม) เอกสาร สวพ.8 พิมพ์ 50 มิลลิลิตร IRAC 4A ความเป็นพิษต่อผึ้งรุนแรง (มีพิษร้ายแรงต่อผึ้ง ตามกรมวิชาการเกษตร 2566) ห้ามพ่นช่วงดอกบาน", [I62, S66, O8], C),
    # --- durian scale
    rec("durian_scale", "dinotefuran", "10% WP",
        "15 กรัม" + W20,
        "เมื่อพบการระบาด พ่นทุก 7 วัน ติดต่อกันอย่างน้อย 2 ครั้ง",
        "", GOV, "IRAC 4A มีพิษร้ายแรงต่อผึ้ง", [S66, D62], V),
    rec("durian_scale", "petroleum_oil", "white oil ไม่ระบุความเข้มข้น",
        "20 มิลลิลิตร" + W20,
        "เมื่อพบปริมาณน้อยบนใบ พ่นให้ทั่ว",
        "", GOV, "IRAC UNM", [I62], V),
    # --- leafhopper
    rec("durian_leafhopper", "flonicamid", "50% WG",
        "5 กรัม" + W20,
        "เมื่อพบการระบาด",
        "", GOV, "ต้นฉบับพิมพ์หน่วยว่า 5 กรัม มล./น้ำ 20 ลิตร ประสิทธิภาพ 69-97% นาน 14 วัน IRAC 29", [S66], V),
    rec("durian_leafhopper", "buprofezin", "25% WP",
        "20 กรัม" + W20,
        "เมื่อพบการระบาด",
        "", GOV, "ประสิทธิภาพ 56-95% นาน 10 วัน IRAC 16", [S66], V),
    rec("durian_leafhopper", "pymetrozine", "50% WG",
        "10 กรัม" + W20,
        "เมื่อพบการระบาด",
        "", GOV, "ประสิทธิภาพ 66-90% นาน 10 วัน IRAC 9B", [S66], V),
    rec("durian_leafhopper", "clothianidin", "16% SG",
        "20 กรัม" + W20,
        "เมื่อพบการระบาด",
        "", GOV, "ประสิทธิภาพ 69-92% นาน 7 วัน IRAC 4A มีพิษร้ายแรงต่อผึ้ง PHI: เอกสารเดียวกันระบุงดพ่น 7 วันสำหรับสารเดียวกัน 16% SG 20 กรัม เฉพาะแถวด้วงหนวดยาว (durian_longhorn_borer) ไม่ได้นำมาใส่แถวนี้", [S66], V),
    rec("durian_leafhopper", "thiamethoxam+lambda_cyhalothrin", "14.1%/10.6% ZC",
        "10 มิลลิลิตร" + W20,
        "เมื่อพบการระบาด",
        "", GOV, "ประสิทธิภาพ 60-90% นาน 7 วัน สารผสม IRAC 4A + 3A นับเป็นการใช้ทั้งสองกลุ่ม", [S66], V),
    # --- african red mite
    rec("african_red_mite", "propargite", "30% WP",
        "30 กรัม" + W20,
        "เมื่อพบการระบาด พ่นให้ทั่วบริเวณหน้าใบแก่ พ่นซ้ำตามความจำเป็น",
        "14", GOV, "PHI 14 วันจากเอกสารปี 2566 IRAC 12C ไม่พ่นสารชนิดเดียวติดต่อกัน", [S66, I62], V),
    rec("african_red_mite", "amitraz", "20% EC",
        "30 มิลลิลิตร" + W20,
        "เมื่อพบการระบาด พ่นให้ทั่วบริเวณหน้าใบแก่ พ่นซ้ำตามความจำเป็น",
        "", GOV, "IRAC 19 ไม่พ่นสารชนิดเดียวติดต่อกัน", [S66, I62], V),
    rec("african_red_mite", "hexythiazox", "1.8% EC [" + S66 + "] ; 2% EC [" + I62 + " ตารางที่ 3 ไม่ระบุอัตรา]",
        "40 มิลลิลิตร" + W20 + " (สำหรับ 1.8% EC)",
        "เมื่อพบการระบาด พ่นให้ทั่วบริเวณหน้าใบแก่ พ่นซ้ำตามความจำเป็น",
        "", GOV, "ความเข้มข้นของสูตรต่างกันระหว่างเอกสาร (1.8% EC กับ 2% EC) IRAC 10A", [S66, I62], C),
]

# ---------------------------------------------------------------- round 5: owner decisions (2026-12-09)
# Carbosulfan and pyrazophos have no usable Thai registration (doa_ard_reg_db_2569). The owner decided to
# drop their recommendation rows but keep the substances in active_ingredients.csv (thai_status NOREG).
REMOVED_AI = {"carbosulfan", "pyrazophos"}
_n = len(RECS)
RECS = [x for x in RECS if not (set(x[1].split("+")) & REMOVED_AI)]
assert _n - len(RECS) == 4, (_n, len(RECS))

# ---------------------------------------------------------------- round 5: visual groups (what the grower can see)
# Groups the grower can pick when he cannot tell the species apart. Diseases have no visual group.
VISUAL = {
    "เพลี้ยไก่แจ้": ["durian_psyllid"],
    "เพลี้ยจักจั่น": ["durian_leafhopper"],
    "เพลี้ยแป้ง": ["mealybugs"],
    "เพลี้ยหอย": ["durian_scale", "coconut_scale"],
    "เพลี้ยไฟ": ["chili_thrips", "flower_thrips_frankliniella", "bean_flower_thrips", "thrips_coloratus",
                 "hawaiian_flower_thrips", "melon_thrips"],
    "เพลี้ยอ่อน": ["cotton_aphid", "black_citrus_aphid"],
    "ไรแดง": ["african_red_mite", "red_mite_oligonychus", "fiji_spider_mite"],
    "หนอนเจาะเมล็ด": ["durian_seed_borer"],
    "หนอนเจาะผล": ["yellow_peach_moth", "tirathaba_fruit_borer", "remelana_butterfly"],
    "หนอนกินดอก": ["flower_caterpillar_autoba", "flower_caterpillar_rapala", "flower_caterpillar_horaga", "cotton_bollworm"],
    "หนอนกินใบ": ["leaf_caterpillar_arctornis", "looper_athisma", "jelly_slug_caterpillar", "leaf_caterpillar_erizada",
                  "leaf_caterpillar_daphnusa", "leaf_caterpillar_paracrama", "leaf_caterpillar_tiruvaca"],
    "หนอนบุ้ง หนอนร่าน": ["hairy_caterpillar_suana", "hairy_caterpillar_olene_inclusa", "hairy_caterpillar_olene_mendosa",
                          "hairy_caterpillar_lymantria", "yellow_tussock_moth", "nettle_caterpillar_setora"],
    "หนอนม้วนใบ": ["leafroller_adoxophyes", "leafroller_archips", "leafroller_homona"],
    "ด้วงหนวดยาวเจาะลำต้น": ["durian_longhorn_borer"],
    "มอดเจาะลำต้น": ["shot_hole_borer"],
    "ด้วงกินใบ": ["leaf_beetle_aprosterna", "gold_dust_weevil", "weevil_platytrachelus"],
    "หนอนกินราก": ["root_grub_leucopholis"],
}
_VG = {pid: g for g, ids in VISUAL.items() for pid in ids}
_pest_ids = [p[0] for p in PESTS]
assert all(pid in _pest_ids for pid in _VG), set(_VG) - set(_pest_ids)
assert all(p[0] in _VG for p in PESTS if p[1] != DIS), [p[0] for p in PESTS if p[1] != DIS and p[0] not in _VG]
_with_rec = {x[0] for x in RECS}
_TH = {p[0]: p[2] for p in PESTS}
VG_SPECIAL = {
    "หนอนกินดอก": " หนอนกินดอก Horaga onyx ตารางต้นฉบับระบุส่วนที่ถูกทำลายว่าใบ จัดไว้กลุ่มนี้ตามชื่อสามัญ; หนอนเจาะสมอฝ้ายกินทั้งดอกและใบ",
    "หนอนเจาะผล": " ผีเสื้อตาลคู่หางไหม้จัดไว้กลุ่มนี้เพราะตารางต้นฉบับระบุส่วนที่ถูกทำลายว่าผล",
    "เพลี้ยแป้ง": " แถวนี้รวมเพลี้ยแป้งแปซิฟิคและเพลี้ยแป้งกาแฟ ซึ่งเอกสารกรมฯ ให้คำแนะนำร่วมกัน แยกด้วยตาไม่ได้",
}

def _vg_note(pid):
    g = _VG[pid]
    members = VISUAL[g]
    tested = [m for m in members if m in _with_rec]
    others = [m for m in members if m not in _with_rec]
    s = "กลุ่มที่มองเห็น (visual_group) " + g + ": "
    if tested:
        s += "ชนิดที่มีคำแนะนำสารจากเอกสารทางการ " + ", ".join(_TH[m] for m in tested)
    else:
        s += "ไม่มีชนิดใดในกลุ่มที่มีคำแนะนำสารจากเอกสารทางการ"
    if others:
        s += "; ไม่มีคำแนะนำสารของตัวเอง " + ", ".join(_TH[m] for m in others)
        if tested:
            s += " ถ้านำสารของชนิดหลักมาใช้กับชนิดเหล่านี้ถือเป็นการอนุมาน ไม่ได้ทดสอบ"
    return s + VG_SPECIAL.get(g, "")

PESTS = [p[:13] + ((p[13] + " | " if p[13] else "") + _vg_note(p[0]), _VG[p[0]]) if p[1] != DIS else p + ("",)
         for p in PESTS]

# ---------------------------------------------------------------- full IRAC / FRAC tables (moa_full.py)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moa_full  # noqa: E402

def _gkey(code):
    """sort key for group codes: numbers first, then lettered codes (IRAC UN*, FRAC P/M/BM/U/NC)."""
    head = code.split(" ")[0]
    num = "".join(ch for ch in code if ch.isdigit())
    letters = "".join(ch for ch in head if ch.isalpha())
    if head and head[0].isdigit():
        lead = head.rstrip("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        return (0, float(lead), letters)
    order = ["P", "BM", "M", "U", "UN", "UNB", "UNE", "UNF", "UNM", "UNP", "UNV", "NC"]
    return (1, order.index(letters) if letters in order else 99, int(num) if num else 0, code)

def _skey(row):  # row = (system, group_code, subgroup, ...)
    return (0 if row[0] == "IRAC" else 1, _gkey(row[1]), row[2])

_SRC = {"IRAC": IRAC, "FRAC": FRAC}
MOA_ALL = [(r[0], r[1], "") + tuple(r[2:]) for r in MOA]  # original rows, subgroup column empty
_have = {(r[0], r[1], r[2]) for r in MOA_ALL}
for g in moa_full.irac_groups() + moa_full.frac_groups():
    assert (g[0], g[1], g[2]) not in _have, ("duplicate group row", g[:3])
    _have.add((g[0], g[1], g[2]))
    MOA_ALL.append(g + ("2026", _SRC[g[0]]))
MOA_ALL.sort(key=_skey)

# lookup index of every named active in the IRAC / FRAC tables
_ai_by_name = {}
for a in AIS:
    _ai_by_name.setdefault(a[1].lower(), a[0])
_AI_LINK = {  # index name (lower case) -> active_ingredients id, where the spelling differs
    "mineral oil": "petroleum_oil",
    "sulfur": "sulfur",
    "sulphur": "sulfur",
    "fosetyl-al": "fosetyl_aluminium",
    "fosetyl-aluminium": "fosetyl_aluminium",
    "phosphorous acid and salts": "phosphonic_acid",
}
_AI_LINK.update(getattr(moa_full, "AI_LINK", {}))
MOA_INDEX = []
_seen = set()
for r in moa_full.irac_index() + moa_full.frac_index():
    key = (r[0].lower(), r[1], r[2])
    assert key not in _seen, ("duplicate index row", key)
    _seen.add(key)
    aid = _AI_LINK.get(r[0].lower()) or _ai_by_name.get(r[0].lower(), "")
    MOA_INDEX.append((r[0], r[1], r[2], r[3], r[4], _SRC[r[1]], r[5], aid))
for x in MOA_INDEX:
    if not x[2]:  # source table prints no code for this active (see notes)
        continue
    assert (x[1], x[2], "") in _have, ("index row points to unknown group", x[:3])
    if x[3]:
        assert (x[1], x[2], x[3]) in _have, ("index row points to unknown subgroup", x[:4])

# cross-check: every coded active ingredient must agree with the index
MISMATCH = []
for a in AIS:
    aid, system, grp, sub = a[0], a[4], a[5], a[6]
    if not system:
        continue
    hits = [x for x in MOA_INDEX if aid in x[7].split(";") and x[1] == system]
    if not hits:
        MISMATCH.append((aid, "not found in %s index" % system))
    elif not any(x[2] == grp and x[3] == sub for x in hits):
        MISMATCH.append((aid, "table %s/%s vs index %s" % (grp, sub, [(x[2], x[3]) for x in hits])))
for m in MISMATCH:
    print("CROSS-CHECK:", *m)

# ---------------------------------------------------------------- write
def write(name, header, rows):
    path = os.path.join(OUT, name)
    with io.open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=",", quotechar='"', quoting=csv.QUOTE_MINIMAL, lineterminator="\r\n")
        w.writerow(header)
        for r in rows:
            assert len(r) == len(header), (name, len(r), len(header), r[0])
            w.writerow(r)
    print(name, len(rows))

write("sources.csv",
      ["id", "author_or_org", "year", "title", "publisher", "doi_or_url", "accessed_date"], SOURCES)
write("moa_groups.csv",
      ["moa_system", "group_code", "subgroup", "group_name_and_moa", "resistance_risk", "cross_resistance_notes", "table_year", "source_id"], MOA_ALL)
write("moa_index.csv",
      ["name_en", "moa_system", "moa_group_code", "moa_subgroup", "chemical_group", "source_id", "notes", "active_ingredient_id"], MOA_INDEX)
write("active_ingredients.csv",
      ["id", "name_en", "name_th", "type", "moa_system", "moa_group_code", "moa_subgroup", "chemical_group",
       "thai_status", "precautions", "source_ids", "verification_status", "notes",
       "once_per_generation", "rainfast_hours", "bee_toxicity", "bee_verified", "max_per_year"], AIS)
write("pests.csv",
      ["id", "type", "name_th", "name_th_alt", "scientific_name", "pathogen_group_or_order", "plant_part_affected",
       "risk_stage", "symptoms", "favorable_conditions", "non_chemical_control", "source_ids", "verification_status", "notes",
       "visual_group"], PESTS)
write("recommendations.csv",
      ["pest_id", "active_ingredient_id", "formulation", "rate", "timing_or_threshold", "phi_days",
       "recommendation_type", "notes", "source_ids", "verification_status"], RECS)
