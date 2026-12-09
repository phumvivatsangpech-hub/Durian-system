# -*- coding: utf-8 -*-
"""Full IRAC (v11.5, Feb 2026) and FRAC (Code List 2026) classification tables, transcribed by hand
from the PDFs on 2026-12-09 (the classification table pages, checked against page images; IRAC also
checked against Appendix 5, the alphabetical list). Imported by build_data.py. Do not edit the CSVs.

Group rows:  (system, group_code, subgroup, group_name_and_moa, resistance_risk, cross_resistance_notes)
Index rows:  (name_en, system, group_code, subgroup, chemical_group, notes)
group_code is always the main group used to decide repeat use; subgroup is "" for a main-group row.
"""

IRAC_NORISK = "IRAC ไม่ได้กำหนดระดับความเสี่ยงรายกลุ่มในตารางนี้"
IRAC_STAR = ("IRAC v11.5 หมายเหตุตาราง f: กลุ่มที่มีเครื่องหมายดอกจัน (8, 13, UN, UNB, UNE, UNF, UNM, UNP, UNV) "
             "สารในกลุ่มเชื่อว่าไม่มีตำแหน่งออกฤทธิ์ร่วมกัน หมุนเวียนกันเองได้ เว้นแต่มีเหตุให้คาดว่าดื้อข้าม")
IRAC_SUB = ("IRAC v11.5 ข้อ 7.4: โอกาสดื้อข้ามระหว่างกลุ่มย่อยในกลุ่มหลักเดียวกันสูงกว่าระหว่างกลุ่มหลัก "
            "ให้นับการพ่นซ้ำตามรหัสกลุ่มหลัก")
IRAC_SUB_LOW = ("IRAC v11.5 ข้อ 7.4: เชื่อว่ามีตำแหน่งออกฤทธิ์เดียวกัน แต่หลักฐานปัจจุบันชี้ว่าความเสี่ยงการดื้อข้ามแบบเมแทบอลิก"
                "ระหว่างกลุ่มย่อยต่ำ; ข้อ 7.4 ยังให้หลีกเลี่ยงการหมุนเวียนระหว่างกลุ่มย่อยเป็นหลักทั่วไป")

# main groups that are NOT already in build_data.MOA (those keep their original rows)
# (code, name and primary site of action, physiological function as printed in the table, extra note)
_IRAC_MAIN_NEW = [
    ("5", "Nicotinic acetylcholine receptor (nAChR) allosteric modulators - Site I", "Nerve action", ""),
    ("6", "Glutamate-gated chloride channel (GluCl) allosteric modulators", "Nerve and muscle action",
     "หมายเหตุตาราง i: พบการดื้อข้ามระหว่าง dicofol, bromopropylate และ abamectin ไม่ควรใช้ต่อกันในโปรแกรมหมุนเวียน"),
    ("7", "Juvenile hormone receptor modulators", "Growth regulation", IRAC_SUB),
    ("8", "Miscellaneous non-specific (multi-site) inhibitors (กลุ่มมีดอกจัน)", "", IRAC_STAR),
    ("11", "Microbial disruptors of insect midgut membranes (includes transgenic crops expressing Bacillus thuringiensis toxins)", "",
     "IRAC v11.5 ข้อ 7.4 (11A): ผลิตภัณฑ์ Bt ที่มุ่งแมลงต่างอันดับกันใช้ร่วมกันได้ การหมุนเวียนระหว่างผลิตภัณฑ์ Bt บางชนิดอาจช่วยจัดการการดื้อได้ ให้ดูคำแนะนำเฉพาะผลิตภัณฑ์"),
    ("13", "Uncouplers of oxidative phosphorylation via disruption of the proton gradient (กลุ่มมีดอกจัน)", "Energy metabolism", IRAC_STAR),
    ("14", "Nicotinic acetylcholine receptor (nAChR) channel blockers", "Nerve action", ""),
    ("15", "Inhibitors of chitin biosynthesis affecting CHS1", "Growth regulation", ""),
    ("17", "Moulting disruptors, Dipteran", "Growth regulation", ""),
    ("18", "Ecdysone receptor agonists", "Growth regulation", ""),
    ("20", "Mitochondrial complex III electron transport inhibitors - Qo site", "Energy metabolism",
     "หมายเหตุตาราง h: มีหลักฐานชัดว่า Bifenazate ออกฤทธิ์ที่ตำแหน่ง Qo และการกลายพันธุ์ที่ทำให้ดื้อ Bifenazate บางแบบดื้อข้ามไปยัง acequinocyl ส่วนตำแหน่งออกฤทธิ์ของ Fluacrypyrim และ Hydramethylnon ยังไม่ได้พิสูจน์; " + IRAC_SUB),
    ("21", "Mitochondrial complex I electron transport inhibitors", "Energy metabolism", IRAC_SUB),
    ("22", "Voltage-dependent sodium channel blockers", "Nerve action", IRAC_SUB_LOW + " (22A กับ 22B)"),
    ("23", "Inhibitors of acetyl-CoA carboxylase", "Lipid synthesis, growth regulation", ""),
    ("24", "Mitochondrial complex IV electron transport inhibitors", "Energy metabolism", IRAC_SUB),
    ("25", "Mitochondrial complex II electron transport inhibitors", "Energy metabolism", IRAC_SUB_LOW + " (25A กับ 25B)"),
    ("28", "Ryanodine receptor modulators", "Nerve and muscle action", ""),
    ("30", "GABA-gated chloride channel allosteric modulators", "Nerve action", ""),
    ("31", "Baculoviruses: host-specific occluded pathogenic viruses", "",
     "หมายเหตุตาราง g: ไวรัสที่มุ่งแมลงต่างอันดับกันใช้ร่วมกันได้ การหมุนเวียนระหว่างไวรัสบางชนิดอาจช่วยจัดการการดื้อได้ ให้ดูคำแนะนำเฉพาะผลิตภัณฑ์"),
    ("32", "Nicotinic acetylcholine receptor (nAChR) allosteric modulators - Site II", "Nerve action", ""),
    ("33", "Calcium-activated potassium channel (KCa2) modulators", "Nerve action", ""),
    ("34", "Mitochondrial complex III electron transport inhibitors - Qi site", "Energy metabolism",
     "ตาราง IRAC ระบุว่าตำแหน่งเป้าหมายแยกจากกลุ่ม 20"),
    ("35", "RNA interference mediated target suppressors", "", ""),
    ("36", "Chordotonal organ modulators - undefined target site", "Nerve action",
     "ตาราง IRAC ระบุว่าโปรตีนเป้าหมายแยกจากกลุ่ม 9 และ 29 แต่ยังไม่ทราบชนิด"),
    ("37", "Vesicular acetylcholine transporter (VAChT) inhibitor", "Nerve action", ""),
    ("UN", "Compounds of unknown or uncertain MoA (กลุ่มมีดอกจัน)", "", IRAC_STAR +
     "; หมายเหตุตาราง i: dicofol กับ bromopropylate ดื้อข้ามกับ abamectin (กลุ่ม 6) ไม่ควรใช้ต่อกัน"),
    ("UNB", "Bacterial agents (non-Bt) of unknown or uncertain MoA (กลุ่มมีดอกจัน)", "", IRAC_STAR),
    ("UNE", "Botanical essence including synthetic, extracts and unrefined oils with unknown or uncertain MoA (กลุ่มมีดอกจัน)", "", IRAC_STAR),
    ("UNF", "Fungal agents of unknown or uncertain MoA (กลุ่มมีดอกจัน)", "", IRAC_STAR),
    ("UNP", "Peptides of unknown or uncertain MoA (กลุ่มมีดอกจัน) ตารางหลักยังไม่มีสาร", "", IRAC_STAR),
    ("UNV", "Viral agents (non-baculovirus) of unknown or uncertain MoA (กลุ่มมีดอกจัน) ตารางหลักยังไม่มีสาร", "", IRAC_STAR),
]
# note: UNM main group already exists in build_data.MOA; groups 26 and 27 are unassigned (table note d)

# subgroups: (main, subgroup, class name as printed)
_IRAC_SUB = [
    ("1", "1A", "Carbamates"), ("1", "1B", "Organophosphates"),
    ("2", "2A", "Cyclodiene Organochlorines"), ("2", "2B", "Phenylpyrazoles (Fiproles)"),
    ("3", "3A", "Pyrethroids, Pyrethrins"), ("3", "3B", "DDT, Methoxychlor"),
    ("4", "4A", "Neonicotinoids"), ("4", "4B", "Nicotine"), ("4", "4C", "Sulfoximines"),
    ("4", "4D", "Butenolides"), ("4", "4E", "Mesoionics"), ("4", "4F", "Pyridylidenes"),
    ("7", "7A", "Juvenile hormone analogues"), ("7", "7B", "Fenoxycarb"), ("7", "7C", "Pyriproxyfen"),
    ("8", "8A", "Alkyl halides"), ("8", "8B", "Chloropicrin"), ("8", "8C", "Fluorides"),
    ("8", "8D", "Borates"), ("8", "8E", "Tartar emetic"), ("8", "8F", "Methyl isothiocyanate generators"),
    ("9", "9B", "Pyridine azomethine derivatives"), ("9", "9D", "Pyropenes"),
    ("10", "10A", "Clofentezine, Diflovidazin, Hexythiazox"), ("10", "10B", "Etoxazole"),
    ("11", "11A", "Bacillus thuringiensis and the insecticidal proteins they produce"), ("11", "11B", "Bacillus sphaericus"),
    ("12", "12A", "Diafenthiuron"), ("12", "12B", "Organotin miticides"), ("12", "12C", "Propargite"), ("12", "12D", "Tetradifon"),
    ("20", "20A", "Hydramethylnon"), ("20", "20B", "Acequinocyl"), ("20", "20C", "Fluacrypyrim"), ("20", "20D", "Bifenazate"),
    ("21", "21A", "METI acaricides and insecticides"), ("21", "21B", "Rotenone"),
    ("22", "22A", "Oxadiazines"), ("22", "22B", "Semicarbazones"),
    ("24", "24A", "Phosphides"), ("24", "24B", "Cyanides"),
    ("25", "25A", "Beta-ketonitrile derivatives"), ("25", "25B", "Carboxanilides"),
]
_SUBLOW = {"4", "22", "25"}


def irac_groups():
    rows = []
    for code, name, phys, note in _IRAC_MAIN_NEW:
        desc = name + ((" ; Primary site / function: " + phys) if phys else "")
        rows.append(("IRAC", code, "", desc, IRAC_NORISK, note))
    for main, sub, cls in _IRAC_SUB:
        note = IRAC_SUB_LOW if main in _SUBLOW else (IRAC_STAR if main == "8" else IRAC_SUB)
        if sub == "10A":
            note = "IRAC v11.5 ข้อ 7.4: Hexythiazox จัดร่วมกับ clofentezine เพราะพบการดื้อข้ามกันแม้โครงสร้างต่างกัน Diflovidazin เป็นสารคล้าย clofentezine; " + IRAC_SUB
        if sub in ("3A", "3B"):
            note = IRAC_SUB + "; ข้อ 7.4: DDT ไม่ใช้ในการเกษตรแล้ว ข้อความ 3A/3B ใช้กับการควบคุมพาหะนำโรคของคนเท่านั้น"
        rows.append(("IRAC", main, sub, "Sub-group " + sub + ": " + cls, IRAC_NORISK, note))
    return rows


def _n(names):
    return [x.strip() for x in names.split("|") if x.strip()]


# (group, subgroup, chemical group / class as printed, names separated by |, note applied to every name)
_IRAC_ACTIVES = [
    ("1", "1A", "Carbamates", "Alanycarb|Aldicarb|Bendiocarb|Benfuracarb|Butocarboxim|Butoxycarboxim|Carbaryl|Carbofuran|Carbosulfan|"
     "Ethiofencarb|Fenobucarb|Formetanate|Furathiocarb|Isoprocarb|Methiocarb|Methomyl|Metolcarb|Oxamyl|Pirimicarb|Propoxur|"
     "Thiodicarb|Thiofanox|Triazamate|Trimethacarb|XMC|Xylylcarb", ""),
    ("1", "1B", "Organophosphates", "Acephate|Azamethiphos|Azinphos-ethyl|Azinphos-methyl|Cadusafos|Chlorethoxyfos|Chlorfenvinphos|"
     "Chlormephos|Chlorpyrifos|Chlorpyrifos-methyl|Coumaphos|Cyanophos|Demeton-S-methyl|Diazinon|Dichlorvos/ DDVP|Dicrotophos|"
     "Dimethoate|Dimethylvinphos|Disulfoton|EPN|Ethion|Ethoprophos|Famphur|Fenamiphos|Fenitrothion|Fenthion|Fosthiazate|"
     "Heptenophos|Imicyafos|Isofenphos|Isopropyl O-(methoxyaminothio-phosphoryl) salicylate|Isoxathion|Malathion|Mecarbam|"
     "Methamidophos|Methidathion|Mevinphos|Monocrotophos|Naled|Omethoate|Oxydemeton-methyl|Parathion|Parathion-methyl|"
     "Phenthoate|Phorate|Phosalone|Phosmet|Phosphamidon|Phoxim|Pirimiphos-methyl|Profenofos|Propetamphos|Prothiofos|"
     "Pyraclofos|Pyridaphenthion|Quinalphos|Sulfotep|Tebupirimfos|Temephos|Terbufos|Tetrachlorvinphos|Thiometon|"
     "Triazophos|Trichlorfon|Vamidothion", ""),
    ("2", "2A", "Cyclodiene Organochlorines", "Chlordane|Endosulfan", ""),
    ("2", "2B", "Phenylpyrazoles (Fiproles)", "Ethiprole|Fipronil", ""),
    ("3", "3A", "Pyrethroids, Pyrethrins", "Acrinathrin|Allethrin|d-cis-trans Allethrin|d-trans Allethrin|Bifenthrin|Bioallethrin|"
     "Bioallethrin S-cyclopentenyl isomer|Bioresmethrin|Cycloprothrin|Cyfluthrin|beta-Cyfluthrin|Cyhalothrin|lambda-Cyhalothrin|"
     "gamma-Cyhalothrin|Cypermethrin|alpha-Cypermethrin|beta-Cypermethrin|theta-cypermethrin|zeta-Cypermethrin", ""),
    ("3", "3A", "Pyrethroids, Pyrethrins", "Cyphenothrin",
     "ต้นฉบับเขียน 'Cyphenothrin , (1R)-trans- isomers]' ในตาราง และ 'Cyphenothrin (1R)-trans- isomers]' ในภาคผนวก 5 (วงเล็บเปิดหายในต้นฉบับ)"),
    ("3", "3A", "Pyrethroids, Pyrethrins", "Deltamethrin", ""),
    ("3", "3A", "Pyrethroids, Pyrethrins", "Empenthrin [(EZ)-(1R)-isomers]",
     "ชื่อตามภาคผนวก 5 ในตารางหลักวงเล็บเปิดหาย"),
    ("3", "3A", "Pyrethroids, Pyrethrins", "Esfenvalerate|Etofenprox|Fenpropathrin|Fenvalerate|Flucythrinate|Flumethrin|tau-Fluvalinate|"
     "Halfenprox|Imiprothrin|Kadethrin|Permethrin|Phenothrin [(1R)-trans- isomer]|Prallethrin|Pyrethrins (pyrethrum)|Resmethrin|"
     "Silafluofen|Tefluthrin|Tetramethrin|Tetramethrin [(1R)-isomers]|Tralomethrin|Transfluthrin", ""),
    ("3", "3B", "DDT, Methoxychlor", "DDT|Methoxychlor", "IRAC ข้อ 7.4: DDT ไม่ใช้ในการเกษตรแล้ว"),
    ("4", "4A", "Neonicotinoids", "Acetamiprid|Clothianidin|Dinotefuran|Imidacloprid|Nitenpyram|Thiacloprid|Thiamethoxam", ""),
    ("4", "4B", "Nicotine", "Nicotine", ""),
    ("4", "4C", "Sulfoximines", "Sulfoxaflor", ""),
    ("4", "4D", "Butenolides", "Flupyradifurone", ""),
    ("4", "4E", "Mesoionics", "Dicloromezotiaz|Fenmezoditiaz|Triflumezopyrim", ""),
    ("4", "4F", "Pyridylidenes", "Flupyrimin", ""),
    ("5", "", "Spinosyns", "Spinetoram|Spinosad", ""),
    ("6", "", "Avermectins, Milbemycins", "Abamectin|Emamectin benzoate|Lepimectin|Milbemectin", ""),
    ("7", "7A", "Juvenile hormone analogues", "Hydroprene|Kinoprene|Methoprene", ""),
    ("7", "7B", "Fenoxycarb", "Fenoxycarb", ""),
    ("7", "7C", "Pyriproxyfen", "Pyriproxyfen", ""),
    ("8", "8A", "Alkyl halides", "1,3-Dichloropropene|Methyl bromide", ""),
    ("8", "8A", "Alkyl halides", "other alkyl halides",
     "แถวกลุ่มเคมี: ตารางเขียน 'Methyl bromide and other alkyl halides' ไม่ได้ระบุชื่อสารอื่นรายตัว"),
    ("8", "8B", "Chloropicrin", "Chloropicrin", ""),
    ("8", "8C", "Fluorides", "Cryolite (Sodium aluminum fluoride)|Sulfuryl fluoride", ""),
    ("8", "8D", "Borates", "Borax|Boric acid|Disodium octaborate|Sodium borate|Sodium metaborate", ""),
    ("8", "8E", "Tartar emetic", "Tartar emetic", ""),
    ("8", "8F", "Methyl isothiocyanate generators", "Dazomet|Metam", ""),
    ("8", "8F", "Methyl isothiocyanate generators", "Methyl isothiocyanate",
     "ชื่อตามตารางหลัก; ภาคผนวก 5 เขียนว่า 'Methyl isocyanate' (8F)"),
    ("9", "9B", "Pyridine azomethine derivatives", "Pymetrozine|Pyrifluquinazon", ""),
    ("9", "9D", "Pyropenes", "Afidopyropen", ""),
    ("10", "10A", "Clofentezine, Diflovidazin, Hexythiazox", "Clofentezine|Diflovidazin|Hexythiazox", ""),
    ("10", "10B", "Etoxazole", "Etoxazole", ""),
    ("11", "11A", "Bacillus thuringiensis and the insecticidal proteins they produce",
     "Bacillus thuringiensis subsp. israelensis|Bacillus thuringiensis subsp. aizawai|Bacillus thuringiensis subsp. kurstaki|"
     "Bacillus thuringiensis subsp. tenebrionis", ""),
    ("11", "11A", "Bacillus thuringiensis and the insecticidal proteins they produce", "Bacillus thuringiensis",
     "ชื่อรวมระดับชนิดตามภาคผนวก 5 (ตารางหลักแยกเป็นสายพันธุ์ย่อย subsp.)"),
    ("11", "11A", "B.t. crop proteins", "Cry1Ab|Cry1Ac|Cry1Fa|Cry1A.105|Cry2Ab|Vip3A|mCry3A|Cry3Ab|Cry3Bb|Cry34Ab1/Cry35Ab1",
     "โปรตีน Bt ในพืชดัดแปลงพันธุกรรม ไม่ใช่สารพ่น การจัดการการดื้อในพืชดัดแปลงไม่ได้อิงการหมุนเวียนกลุ่ม (ตาราง IRAC)"),
    ("11", "11B", "Bacillus sphaericus", "Bacillus sphaericus", ""),
    ("12", "12A", "Diafenthiuron", "Diafenthiuron", ""),
    ("12", "12B", "Organotin miticides", "Azocyclotin|Cyhexatin|Fenbutatin oxide", ""),
    ("12", "12C", "Propargite", "Propargite", ""),
    ("12", "12D", "Tetradifon", "Tetradifon", ""),
    ("13", "", "Pyrroles", "Chlorfenapyr", ""),
    ("13", "", "Dinitrophenols", "DNOC", ""),
    ("13", "", "Sulfluramid", "Sulfluramid", "ภาคผนวก 5 สะกด 'Sulfuramid'"),
    ("14", "", "Nereistoxin analogues", "Bensultap|Cartap hydrochloride|Thiocyclam|Thiosultap-sodium", ""),
    ("15", "", "Benzoylureas", "Bistrifluron|Chlorfluazuron|Diflubenzuron|Flucycloxuron|Flufenoxuron|Hexaflumuron|Lufenuron|"
     "Novaluron|Noviflumuron|Teflubenzuron|Triflumuron", ""),
    ("16", "", "Buprofezin", "Buprofezin", ""),
    ("17", "", "Cyromazine", "Cyromazine", ""),
    ("18", "", "Diacylhydrazines", "Chromafenozide|Halofenozide|Methoxyfenozide|Tebufenozide", ""),
    ("19", "", "Amitraz", "Amitraz", ""),
    ("20", "20A", "Hydramethylnon", "Hydramethylnon", ""),
    ("20", "20B", "Acequinocyl", "Acequinocyl", ""),
    ("20", "20C", "Fluacrypyrim", "Fluacrypyrim", ""),
    ("20", "20D", "Bifenazate", "Bifenazate", ""),
    ("21", "21A", "METI acaricides and insecticides", "Fenazaquin|Fenpyroximate|Pyridaben|Pyrimidifen|Tebufenpyrad|Tolfenpyrad", ""),
    ("21", "21B", "Rotenone", "Rotenone (Derris)", ""),
    ("22", "22A", "Oxadiazines", "Indoxacarb", ""),
    ("22", "22B", "Semicarbazones", "Metaflumizone", ""),
    ("23", "", "Tetronic and Tetramic acid derivatives", "Spidoxamat|Spirodiclofen|Spiromesifen|Spiropidion|Spirotetramat", ""),
    ("24", "24A", "Phosphides", "Aluminium phosphide|Calcium phosphide|Phosphine|Zinc phosphide", ""),
    ("24", "24B", "Cyanides", "Calcium cyanide|Potassium cyanide|Sodium cyanide", ""),
    ("24", "24B", "Cyanides", "Cyanide", "มีเฉพาะในภาคผนวก 5 (24B) ไม่มีในตารางหลัก"),
    ("25", "25A", "Beta-ketonitrile derivatives", "Cyenopyrafen|Cyflumetofen", ""),
    ("25", "25B", "Carboxanilides", "Pyflubumide", ""),
    ("28", "", "Diamides", "Chlorantraniliprole|Cyantraniliprole|Cyclaniliprole|Flubendiamide|Tetraniliprole", ""),
    ("29", "", "Flonicamid", "Flonicamid", ""),
    ("30", "", "Isoxazolines", "Isocycloseram", ""),
    ("30", "", "Meta-diamides", "Broflanilide|Cyproflanilide|Fluxametamide", ""),
    ("31", "", "Granuloviruses (GVs)", "Cydia pomonella GV|Thaumatotibia leucotreta GV", ""),
    ("31", "", "Nucleopolyhedroviruses (NPVs)", "Anticarsia gemmatalis MNPV|Helicoverpa armigera NPV", ""),
    ("32", "", "GS-omega/kappa HXTX-Hv1a peptide", "GS-omega/kappa HXTX-Hv1a peptide", ""),
    ("33", "", "Acynonapyr", "Acynonapyr", ""),
    ("34", "", "Flometoquin", "Flometoquin", ""),
    ("35", "", "Ribonucleic Acids (RNA)", "Ledprona|Vadescana", ""),
    ("35", "", "Ribonucleic Acids (RNA)", "Tepasna",
     "ภาคผนวก 6 สารรอขึ้นทะเบียน รหัสกลุ่มเป็นข้อเสนอ จะยืนยันหลังขึ้นทะเบียนครั้งแรก"),
    ("36", "", "Pyridazine pyrazolecarboxamides", "Dimpropyridaz", ""),
    ("37", "", "Oxazosulfyl", "Oxazosulfyl", ""),
    ("UN", "", "", "Azadirachtin|Benzoximate|Benzpyrimoxan|Bromopropylate|Chinomethionat|Dicofol|Lime sulfur|Mancozeb|Pyridalyl|Sulfur", ""),
    ("UNB", "", "", "Burkholderia spp|Wolbachia pipientis (Zap)", ""),
    ("UNE", "", "", "Chenopodium ambrosioides near ambrosioides extract|Clitoria ternatea extract|"
     "Fatty acid monoesters with glycerol or propanediol|Neem oil|Nonanoic acid|Sabadilla extract", ""),
    ("UNF", "", "", "Akanthomyces muscarius Ve6|Beauveria bassiana strains|Metarhizium brunneum strain F52|"
     "Paecilomyces fumosoroseus Apopka strain 97", ""),
    ("UNM", "", "", "Diatomaceous earth|Mineral oil|Polydimethylsiloxane (PDMS)", ""),
    ("UNM", "", "", "Perlite", "ภาคผนวก 6 สารรอขึ้นทะเบียน รหัสกลุ่มเป็นข้อเสนอ จะยืนยันหลังขึ้นทะเบียนครั้งแรก"),
    ("UNP", "", "", "U1-AGTX-Ta1b-QA Peptide", "ภาคผนวก 6 สารรอขึ้นทะเบียน รหัสกลุ่มเป็นข้อเสนอ จะยืนยันหลังขึ้นทะเบียนครั้งแรก"),
]
_IRAC_EXTRA_NOTE = {
    "Abamectin": "หมายเหตุตาราง i: ดื้อข้ามกับ dicofol และ bromopropylate (UN) ไม่ควรใช้ต่อกัน",
    "Dicofol": "หมายเหตุตาราง i: ดื้อข้ามกับ bromopropylate และ abamectin (กลุ่ม 6) ไม่ควรใช้ต่อกัน",
    "Bromopropylate": "หมายเหตุตาราง i: ดื้อข้ามกับ dicofol และ abamectin (กลุ่ม 6) ไม่ควรใช้ต่อกัน",
    "Mancozeb": "IRAC จัดเป็น UN ในฐานะสารกำจัดไร; FRAC จัดเป็นสารป้องกันกำจัดโรคกลุ่ม M 03",
    "Sulfur": "IRAC จัดเป็น UN ในฐานะสารกำจัดแมลงและไร; FRAC จัดเป็นสารป้องกันกำจัดโรคกลุ่ม M 02",
    "Hexythiazox": "IRAC ข้อ 7.4: จัดร่วมกับ clofentezine เพราะดื้อข้ามกัน",
    "Bifenazate": "หมายเหตุตาราง h: การกลายพันธุ์ที่ดื้อ Bifenazate บางแบบดื้อข้ามไปยัง acequinocyl",
    "Acequinocyl": "หมายเหตุตาราง h: ดื้อข้ามกับ Bifenazate ได้ในบางการกลายพันธุ์",
    "Flubendiamide": "ภาคผนวก 5 สะกด 'Flubendimide'",
    "Spiropidion": "ภาคผนวก 5 สะกด 'Spriropidion'",
    "Cryolite (Sodium aluminum fluoride)": "ภาคผนวก 5 เขียนว่า 'Cryolite'",
    "GS-omega/kappa HXTX-Hv1a peptide": "ภาคผนวก 5 เขียนว่า 'GS-omega/kappa HXTX-Hv1a'",
}


def irac_index():
    rows = []
    for grp, sub, chem, names, note in _IRAC_ACTIVES:
        for nm in _n(names):
            extra = _IRAC_EXTRA_NOTE.get(nm, "")
            rows.append((nm, "IRAC", grp, sub, chem, "; ".join(x for x in (note, extra) if x)))
    return rows


# ---------------------------------------------------------------- FRAC Code List 2026
# Group rows for FRAC codes not already in build_data.MOA:
# (code, "target site code + target site; group name", resistance risk as printed, comments as printed)
RM = "Resistance Management required"
FRAC_GROUPS_NEW = [
    # A: nucleic acids metabolism and chromatin regulation
    ("8", "A2 adenosin-deaminase; hydroxy-(2-amino-) pyrimidines", "Medium Risk",
     "resistance and cross-resistance known in powdery mildews; " + RM),
    ("32", "A3 DNA/RNA synthesis (proposed); heteroaromatics", "resistance not known", ""),
    ("31", "A4 DNA topoisomerase type II (gyrase); carboxylic acids", "risk in fungi unknown",
     "bactericide, resistance known; " + RM),
    ("52", "A5 inhibition of dihydroorotate dehydrogenase within de novo pyrimidine biosynthesis; DHODHI-fungicides",
     "Medium to High Risk", RM),
    ("56", "A6 class II histone deacetylase; HDAC inhibitors", "Medium Risk", "resistance not known; " + RM),
    # B: cytoskeleton and motor protein
    ("10", "B2 tubulin polymerization; N-phenyl carbamates", "High Risk",
     "resistance known, target site mutation E198K, negative cross-resistance to benzimidazoles; " + RM),
    ("22", "B3 tubulin polymerization; benzamides, thiazole carboxamide", "Low to Medium Risk", RM),
    ("20", "B4 cell division (unknown site); phenylureas", "resistance not known", ""),
    ("43", "B5 delocalisation of spectrin-like proteins; benzamides", "Medium Risk",
     "resistant isolates detected in grapevine downy mildew; " + RM),
    ("47", "B6 actin/ myosin/ fimbrin function; cyanoacrylates", "Medium to High Risk",
     "resistance known in Fusarium graminearum, target site mutations in the gene coding for myosin-5 found in lab studies; " + RM),
    ("50", "B6 actin/ myosin/ fimbrin function; aryl-phenyl-ketones", "Medium Risk",
     "less sensitive isolates detected in powdery mildews (Blumeria and Sphaerotheca); " + RM + "; Reclassified from U8 in 2018"),
    ("53", "B7 tubulin dynamics modulator; pyridazine", "High risk", ""),
    # C: respiration
    ("39", "C1 complex I NADH oxido-reductase; pyrimidinamines, pyrazole-MET1, Quinazoline", "resistance not known", ""),
    ("11A", "C3 complex III: cytochrome bc1 (ubiquinol oxidase) at Qo site (cyt b gene); QoI-fungicides (Quinone outside Inhibitors; Subgroup A)",
     "High Risk", "Resistance not known, not cross-resistant with Code 11 fungicides on G143A mutants; see FRAC QoI Guidelines for Resistance Management"),
    ("21", "C4 complex III: cytochrome bc1 (ubiquinone reductase) at Qi site; QiI-fungicides (Quinone inside Inhibitors)",
     "resistance risk unknown but assumed to be medium to high (mutations at target site known in model organisms)",
     RM + "; no spectrum overlap with the Oomycete-fungicides cyazofamid and amisulbrom"),
    ("29", "C5 uncouplers of oxidative phosphorylation", "Low Risk (2,6-dinitro-anilines); dinitrophenyl-crotonates: resistance not known",
     "dinitrophenyl-crotonates: also acaricidal activity; fluazinam: however, resistance claimed in Botrytis in Japan; "
     "(pyr.-hydrazones) (ferimzone) reclassified to U 14 in 2012"),
    ("30", "C6 inhibitors of oxid. phosphorylation, ATP synthase; organo tin compounds", "Low to Medium Risk", "some resistance cases known"),
    ("38", "C7 ATP transport (proposed); thiophene-carboxamides", "Low Risk", "resistance reported"),
    ("45", "C8 complex III: cytochrome bc1 (ubiq. reductase) at Qi and Qo site (stigmatellin binding mode); "
     "QioSI fungicide (Quinone inside and outside inhibitor, stigmatellin binding mode)",
     "assumed to be medium to high (single site inhibitor)", "not cross-resistant to QoI fungicides; " + RM),
    # D: amino acids and protein synthesis
    ("9", "D1 methionine biosynthesis (proposed) (cgs gene); AP-fungicides (Anilino-Pyrimidines)", "Medium Risk",
     "resistance known in Botrytis and Venturia, sporadically in Oculimacula; see FRAC AP Guidelines for Resistance Management"),
    ("23", "D2 protein synthesis (ribosome, termination step); enopyranuronic acid antibiotic", "Low to Medium Risk", RM),
    ("24", "D3 protein synthesis (ribosome, initiation step); hexopyranosyl antibiotic", "Medium Risk",
     "resistance known in fungal and bacterial (P. glumae) pathogens; " + RM),
    ("25", "D4 protein synthesis (ribosome, initiation step); glucopyranosyl antibiotic", "High Risk",
     "bactericide, resistance known; " + RM),
    ("41", "D5 protein synthesis (ribosome, elongation step); tetracycline antibiotic", "High Risk",
     "bactericide, resistance known; " + RM),
    ("54", "D6 leucyl-tRNA synthetase (LeuRS); benzoxaboroles", "Low Risk due to exclusive post-harvest use", ""),
    # E: signal transduction
    ("13", "E1 signal transduction (mechanism unknown); aza-naphthalenes", "Medium Risk",
     "resistance to quinoxyfen known; " + RM + "; cross-resistance found in Erysiphe necator but not in Blumeria graminis"),
    ("12", "E2 MAP/Histidine-Kinase in osmotic signal transduction (os-2, HOG1); PP-fungicides (PhenylPyrroles)", "Low to Medium Risk",
     "resistance found sporadically, mechanism speculative; " + RM),
    ("2", "E3 MAP/Histidine-Kinase in osmotic signal transduction (os-1, Daf1); dicarboximides", "Medium to High Risk",
     "resistance common in Botrytis and some other pathogens, several mutations in OS-1, mostly I365S; "
     "cross-resistance common between the group members; see FRAC Dicarboximide Guidelines for Resistance Management"),
    # F: lipid synthesis or transport / membrane integrity or function
    # (F1 formerly dicarboximides; F5 formerly CAA-fungicides; F6 formerly Bacillus amyloliquefaciens strains (FRAC Code 44),
    #  reclassified to BM02 in 2020; F7 formerly tea tree oil and plant oils, FRAC Code 46, reclassified to BM01 in 2021: no code row)
    ("14", "F3 cell peroxidation (proposed); AH-fungicides (Aromatic Hydrocarbons) (chlorophenyls, nitroanilines), heteroaromatics",
     "Low to Medium Risk", "resistance known in some fungi; cross-resistance patterns complex due to different activity spectra"),
    ("28", "F4 cell membrane permeability, fatty acids (proposed); Carbamates", "Low to Medium Risk", RM),
    ("48", "F8 ergosterol binding; Polyene", "resistance not known", "agricultural, food and topical medical uses"),
    ("49", "F9 lipid homeostasis and transfer/storage; OSBPI-fungicides (oxysterol binding protein homologue inhibition)",
     "resistance risk assumed to be medium to high (single site inhibitor)", RM + "; (previously U15)"),
    ("51", "F10 interaction with lipid fraction of the cell membrane, with multiple effects on cell membrane integrity; protein fragment",
     "resistance not known", ""),
    # G: sterol biosynthesis in membranes (code 3 already in build_data.MOA)
    ("5", "G2 delta14-reductase and delta8->delta7-isomerase in sterol biosynthesis (erg24, erg2); Amines (\"morpholines\") (SBI: Class II)",
     "Low to Medium Risk", "decreased sensitivity for powdery mildews, cross-resistance within the group generally found but not to other SBI classes; "
     "see FRAC SBI Guidelines for Resistance Management"),
    ("17", "G3 3-keto reductase, C4-demethylation (erg27); KRI-fungicides (KetoReductase Inhibitors) (SBI: Class III)",
     "Low to Medium Risk", RM),
    ("18", "G4 squalene-epoxidase in sterol biosynthesis (erg1); (SBI class IV)", "resistance not known",
     "thiocarbamates: fungicidal and herbicidal activity; allylamines: medical fungicides only"),
    # H: cell wall biosynthesis
    ("26", "H3 formerly glucopyranosyl antibiotic (validamycin)", "",
     "reclassified to U18 (ตาราง 2026 ไม่มีสารในรหัสนี้แล้ว validamycin อยู่ที่ U 18; FRAC ไม่นำรหัสเดิมมาใช้ซ้ำ)"),
    ("19", "H4 chitin synthase; polyoxins", "Medium Risk", "resistance known; " + RM),
    ("40", "H5 cellulose synthase; CAA-fungicides (Carboxylic Acid Amides)", "Low to Medium Risk",
     "resistance known in Plasmopara viticola but not in Phytophthora infestans; cross-resistance between all members of the CAA group; "
     "see FRAC CAA Guidelines for Resistance Management"),
    ("55", "H6 GWT-1 protein in glycosylphosphatidylinositol-anchor biosynthesis; GWT-1 inhibitors", "Medium Risk",
     "resistance not known; " + RM),
    # I: melanin synthesis in cell wall
    ("16.1", "I1 reductase in melanin biosynthesis; MBI-R (Melanin Biosynthesis Inhibitors - Reductase)", "resistance not known", ""),
    ("16.2", "I2 dehydratase in melanin biosynthesis; MBI-D (Melanin Biosynthesis Inhibitors - Dehydratase)", "Medium Risk",
     "resistance known; " + RM),
    ("16.3", "I3 polyketide synthase in melanin biosynthesis; MBI-P (Melanin Biosynthesis Inhibitors - Polyketide synthase)",
     "resistance not known", "additional activity against bacteria and fungi through induction of host plant defence"),
    # J: RNA interference
    ("57", "J1 Erysiphe necator's cytochrome P450 sterol 14-alpha demethylase; CYP51 (ERG11); OR896534; RNAi-fungicides",
     "Medium Risk", "resistance not known"),
    # P: host plant defence induction (P 07 already in build_data.MOA)
    ("P 01", "P 01 salicylate-related; benzo-thiadiazole (BTH)", "resistance not known", ""),
    ("P 02", "P 02 salicylate-related; benzisothiazole", "resistance not known", ""),
    ("P 03", "P 03 salicylate-related; thiadiazole-carboxamide", "resistance not known", ""),
    ("P 04", "P 04 polysaccharide elicitors; natural compound", "resistance not known", ""),
    ("P 05", "P 05 anthraquinone elicitors; plant extract", "resistance not known", ""),
    ("P 06", "P 06 microbial elicitors; microbial", "resistance not known", ""),
    ("P 08", "P 08 salicylate-related; isothiazole", "resistance not known", "activates SAR both up- and downstream of SA"),
    ("P 09", "P 09 peptide elicitors; flagellin peptide", "resistance not known", ""),
    ("P 10", "P 10 defence priming agents; natural small molecule metabolite", "resistance not known", ""),
    ("P 11", "P 11 SAR elicitor-activation of PR protein genes and phytoalexins; plant extract", "resistance not known", ""),
    # U: unknown mode of action (U numbers not appearing in the list derive from reclassified fungicides)
    # (formerly phosphonates FRAC code 33, reclassified to P 07 in 2018; formerly methasulfocarb FRAC code 42,
    #  reclassified to M 12 in 2018: no code row)
    ("27", "unknown; cyanoacetamide-oxime", "Low to Medium Risk", "resistance claims described; " + RM),
    ("34", "unknown; phthalamic acids", "resistance not known", ""),
    ("35", "unknown; benzotriazines", "resistance not known", ""),
    ("36", "unknown; benzene-sulfonamides", "resistance not known", ""),
    ("37", "unknown; pyridazinones", "resistance not known", ""),
    ("U 06", "unknown; phenyl-acetamide", "", "resistance in Sphaerotheca; " + RM),
    ("U 12", "cell membrane disruption (proposed); guanidines", "Low to Medium Risk",
     "resistance known in Venturia inaequalis; Resistance Management recommended"),
    ("U 13", "unknown; thiazolidine", "", "resistance in Sphaerotheca and Podosphaera xanthii; " + RM),
    ("U 14", "unknown; pyrimidinone-hydrazones", "resistance not known", "(previously C5)"),
    ("U 16", "complex III: cytochrome bc1, unknown binding site (proposed); 4-quinolyl-acetate",
     "resistance risk unknown but assumed to be medium", "not cross-resistant to QoI; " + RM),
    ("U 17", "unknown; tetrazolyloxime", "resistance not known", "not cross-resistant to PA, QoI, CAA"),
    ("U 18", "unknown (inhibition of trehalase); glucopyranosyl antibiotic", "resistance not known",
     "induction of host plant defence by trehalose proposed (previously H3)"),
    ("U 19", "unknown; nereistoxin analogues", "resistance not known", "not cross-resistant to DMI, QoI, SDHI"),
    # NC: not specified
    ("NC", "Not specified: unknown target site; diverse", "resistance not known",
     "ตาราง FRAC ระบุเป็นกลุ่มกว้าง: mineral oils, organic oils, inorganic salts, material of biological origin"),
    # M: chemicals with multi-site activity (M 01-M 03 already in build_data.MOA)
    ("M 04", "multi-site contact activity; phthalimides (electrophiles)", "generally considered as a low risk group without any signs of resistance developing to the fungicides", ""),
    ("M 05", "multi-site contact activity; chloronitriles (phthalonitriles) (unspecified mechanism)", "generally considered as a low risk group without any signs of resistance developing to the fungicides", ""),
    ("M 06", "multi-site contact activity; sulfamides (electrophiles)", "generally considered as a low risk group without any signs of resistance developing to the fungicides", ""),
    ("M 07", "multi-site contact activity; bis-guanidines (membrane disruptors, detergents)", "generally considered as a low risk group without any signs of resistance developing to the fungicides", ""),
    ("M 08", "multi-site contact activity; triazines (unspecified mechanism)", "generally considered as a low risk group without any signs of resistance developing to the fungicides", ""),
    ("M 09", "multi-site contact activity; quinones (anthraquinones) (electrophiles)", "generally considered as a low risk group without any signs of resistance developing to the fungicides", ""),
    ("M 10", "multi-site contact activity; quinoxalines (electrophiles)", "generally considered as a low risk group without any signs of resistance developing to the fungicides", ""),
    ("M 11", "multi-site contact activity; maleimide (electrophiles)", "generally considered as a low risk group without any signs of resistance developing to the fungicides", ""),
    ("M 12", "multi-site contact activity; thiocarbamate (electrophiles)", "generally considered as a low risk group without any signs of resistance developing to the fungicides", "reclassified from U42 in 2018"),
    ("M 13", "multi-site contact activity; inorganic (electrophiles)", "generally considered as a low risk group without any signs of resistance developing to the fungicides", ""),
    # BM: biologicals with multiple modes of action (BM 02 already in build_data.MOA)
    ("BM 01", "Biologicals with multiple modes of action: Plant extracts", "resistance not known",
     "รวมสารที่ย้ายมาจาก M12 (BLAD) และ F7 (tea tree oil, plant oils) ดูหมายเหตุรายสาร"),
    ("BM 03", "Biologicals with multiple modes of action: Purified metabolites from plant or microbial sources, or synthetic or "
     "enzymatically produced versions of these metabolites", "resistance not known", ""),
]

# index names that link to an existing active_ingredients.csv id although the spelling differs
AI_LINK = {
    "copper (different salts)": "copper_oxychloride;copper_hydroxide;cuprous_oxide",
    "mineral oils": "petroleum_oil",
}
_TRICHO = "ลิงก์กับ trichoderma_spp ระดับสกุล ผลิตภัณฑ์ในไทยอาจไม่ใช่สายพันธุ์นี้ ให้ดูชื่อสายพันธุ์บนฉลาก"
_BSUB = "ลิงก์กับ bacillus_subtilis ระดับชนิด ผลิตภัณฑ์ในไทยอาจไม่ใช่สายพันธุ์นี้ ให้ดูชื่อสายพันธุ์บนฉลาก"
for _s in ("Trichoderma atroviride strain I-1237", "Trichoderma atroviride strain LU132", "Trichoderma atroviride strain SC1",
           "Trichoderma atroviride strain SKT-1", "Trichoderma atroviride strain 77B", "Trichoderma atroviride strain K5",
           "Trichoderma asperellum strain T34", "Trichoderma asperellum strain kd", "Trichoderma afroharzianum strain T-22",
           "Trichoderma virens strain G-41", "Trichoderma harzianum"):
    AI_LINK[_s.lower()] = "trichoderma_spp"
for _s in ("Bacillus subtilis strain AFS032321", "Bacillus subtilis strain Y1336", "Bacillus subtilis strain HAI-0404",
           "Bacillus subtilis strain RTI477"):
    AI_LINK[_s.lower()] = "bacillus_subtilis"
_GENUS = "ต้นฉบับย่อชื่อสกุล (เช่น T.) ชื่อสกุลเต็มมาจากช่อง biological group ของแถวเดียวกัน"

# (FRAC code, "group name: chemical or biological group", names separated by |, note)
FRAC_ACTIVES = [
    # A
    ("4", "PA-fungicides (PhenylAmides): acylalanines",
     "benalaxyl|benalaxyl-M (=kiralaxyl)|furalaxyl|metalaxyl|metalaxyl-M (=mefenoxam)", ""),
    ("4", "PA-fungicides (PhenylAmides): oxazolidinones", "oxadixyl", ""),
    ("4", "PA-fungicides (PhenylAmides): butyrolactones", "ofurace", ""),
    ("8", "hydroxy-(2-amino-) pyrimidines", "bupirimate|dimethirimol|ethirimol", ""),
    ("32", "heteroaromatics: isoxazoles", "hymexazole", ""),
    ("32", "heteroaromatics: isothiazolones", "octhilinone", ""),
    ("", "heteroaromatics: imino-tosyl pyrimidinone", "flumetylsulforim",
     "อยู่ใต้ A3 DNA/RNA synthesis (proposed) แต่ช่อง FRAC group code ของแถวนี้ในต้นฉบับว่าง ไม่มีตัวเลข จึงไม่ใส่รหัส (ช่องติดกันเป็นรหัส 32) ตรวจกับฉบับปรับปรุงถัดไป"),
    ("31", "carboxylic acids", "oxolinic acid", "bactericide"),
    ("52", "DHODHI-fungicides: phenyl-propanol", "ipflufenoquin", ""),
    ("52", "DHODHI-fungicides: dihydroisoquinoline", "quinofumelin", ""),
    ("52", "DHODHI-fungicides: quinoline amide", "feneptamidoquin", ""),
    ("56", "HDAC inhibitors: oxadiazol benzamides", "flufenoxadiazam", ""),
    # B
    ("1", "MBC-fungicides: benzimidazoles", "benomyl|carbendazim|fuberidazole|thiabendazole", ""),
    ("1", "MBC-fungicides: thiophanates", "thiophanate|thiophanate-methyl", ""),
    ("10", "N-phenyl carbamates", "diethofencarb", ""),
    ("22", "benzamides: toluamides", "zoxamide", ""),
    ("22", "thiazole carboxamide: ethylamino-thiazole-carboxamide", "ethaboxam", ""),
    ("20", "phenylureas", "pencycuron", ""),
    ("43", "benzamides: pyridinylmethyl-benzamides", "fluopicolide|fluopimomide", ""),
    ("47", "cyanoacrylates: aminocyanoacrylates", "phenamacril", ""),
    ("50", "aryl-phenyl-ketones: benzophenone", "metrafenone", ""),
    ("50", "aryl-phenyl-ketones: benzoylpyridine", "pyriofenone", ""),
    ("53", "pyridazine", "pyridachlometyl", ""),
    # C
    ("39", "pyrimidinamines", "diflumetorim", ""),
    ("39", "pyrazole-MET1: pyrazole-5-carboxamides", "tolfenpyrad", "IRAC จัดเป็น 21A ในฐานะสารกำจัดแมลง"),
    ("39", "pyrazole-MET1: 4-benzyloxyimino-methyl-pyrazole", "fenpyroximate", "IRAC จัดเป็น 21A ในฐานะสารกำจัดไร"),
    ("39", "Quinazoline: quinazoline", "fenazaquin", "IRAC จัดเป็น 21A ในฐานะสารกำจัดไร"),
    ("7", "SDHI: phenyl-benzamides", "benodanil|flutolanil|mepronil", ""),
    ("7", "SDHI: phenyl-oxo-ethyl thiophene amide", "isofetamid", ""),
    ("7", "SDHI: pyridinyl-ethyl-benzamides", "fluopyram", ""),
    ("7", "SDHI: phenyl-cyclobutyl-pyridineamide", "cyclobutrifluram", ""),
    ("7", "SDHI: furan-carboxamides", "fenfuram", ""),
    ("7", "SDHI: oxathiin-carboxamides", "carboxin|oxycarboxin", ""),
    ("7", "SDHI: thiazole-carboxamides", "thifluzamide", ""),
    ("7", "SDHI: pyrazole-4-carboxamides", "benzovindiflupyr|bixafen|fluindapyr|fluxapyroxad|furametpyr|inpyrfluxam|"
     "isopyrazam|penflufen|penthiopyrad|sedaxane", ""),
    ("7", "SDHI: N-cyclopropyl-N-benzyl-pyrazole-carboxamides", "isoflucypram", ""),
    ("7", "SDHI: N-methoxy-(phenyl-ethyl)-pyrazole-carboxamides", "pydiflumetofen", ""),
    ("7", "SDHI: pyridine-carboxamides", "boscalid", ""),
    ("7", "SDHI: pyrazine-carboxamides", "pyraziflumid", ""),
    ("11", "QoI-fungicides: methoxy-acrylates", "azoxystrobin|bifemetstrobin|coumoxystrobin|enoxastrobin|flufenoxystrobin|"
     "picoxystrobin|pyraoxystrobin", ""),
    ("11", "QoI-fungicides: methoxy-acetamide", "mandestrobin", ""),
    ("11", "QoI-fungicides: methoxy-carbamates", "pyraclostrobin|pyrametostrobin|triclopyricarb", ""),
    ("11", "QoI-fungicides: oximino-acetates", "kresoxim-methyl|trifloxystrobin", ""),
    ("11", "QoI-fungicides: oximino-acetamides", "dimoxystrobin|fenaminstrobin|metominostrobin|orysastrobin", ""),
    ("11", "QoI-fungicides: oxazolidine-diones", "famoxadone", ""),
    ("11", "QoI-fungicides: dihydro-dioxazines", "fluoxastrobin", ""),
    ("11", "QoI-fungicides: imidazolinones", "fenamidone", ""),
    ("11", "QoI-fungicides: benzyl-carbamates", "pyribencarb", ""),
    ("11A", "QoI-fungicides (Subgroup A): tetrazolinones", "metyltetraprole",
     "เป้าหมาย C3 ตำแหน่ง Qo เดียวกับรหัส 11 แต่ FRAC ระบุว่าไม่ดื้อข้ามกับรหัส 11 ในเชื้อกลายพันธุ์ G143A"),
    ("21", "QiI-fungicides: cyano-imidazole", "cyazofamid", ""),
    ("21", "QiI-fungicides: sulfamoyl-triazole", "amisulbrom", ""),
    ("21", "QiI-fungicides: picolinamides", "fenpicoxamid|florylpicoxamid|metarylpicoxamid", ""),
    ("29", "dinitrophenyl-crotonates", "binapacryl|meptyldinocap|dinocap", ""),
    ("29", "2,6-dinitro-anilines", "fluazinam", ""),
    ("30", "organo tin compounds: tri-phenyl tin compounds", "fentin acetate|fentin chloride|fentin hydroxide", ""),
    ("38", "thiophene-carboxamides", "silthiofam", ""),
    ("45", "QioSI fungicide: triazolo-pyrimidylamine", "ametoctradin", ""),
    # D
    ("9", "AP-fungicides (Anilino-Pyrimidines): anilino-pyrimidines", "cyprodinil|mepanipyrim|pyrimethanil", ""),
    ("23", "enopyranuronic acid antibiotic", "blasticidin-S", ""),
    ("24", "hexopyranosyl antibiotic", "kasugamycin", ""),
    ("25", "glucopyranosyl antibiotic", "streptomycin", "bactericide"),
    ("41", "tetracycline antibiotic", "oxytetracycline", "bactericide"),
    ("54", "benzoxaboroles", "tavaborole", "ใช้หลังเก็บเกี่ยวเท่านั้นตามตาราง FRAC"),
    # E
    ("13", "aza-naphthalenes: aryloxyquinoline", "quinoxyfen", ""),
    ("13", "aza-naphthalenes: quinazolinone", "proquinazid", ""),
    ("12", "PP-fungicides (PhenylPyrroles): phenylpyrroles", "fenpiclonil|fludioxonil", ""),
    ("2", "dicarboximides", "chlozolinate|dimethachlone|iprodione|procymidone|vinclozolin", ""),
    # F
    ("6", "phosphoro-thiolates", "edifenphos|iprobenfos (IBP)|pyrazophos", ""),
    ("6", "Dithiolanes: dithiolanes", "isoprothiolane", ""),
    ("14", "AH-fungicides (Aromatic Hydrocarbons): aromatic hydrocarbons",
     "biphenyl|chloroneb|dicloran|quintozene (PCNB)|tecnazene (TCNB)|tolclofos-methyl", ""),
    ("14", "heteroaromatics: 1,2,4-thiadiazoles", "etridiazole", ""),
    ("28", "Carbamates: carbamates", "iodocarb|propamocarb|prothiocarb", ""),
    ("48", "Polyene: amphoteric macrolide antifungal antibiotic from Streptomyces natalensis or S. chattanoogensis",
     "natamycin (pimaricin)", ""),
    ("49", "OSBPI-fungicides: piperidinyl-thiazole-isoxazolines", "oxathiapiprolin|fluoxapiprolin", ""),
    ("51", "protein fragment: polypeptide", "polypeptide ASFBIOF01-02", ""),
    # G
    ("3", "DMI-fungicides: piperazines", "triforine", ""),
    ("3", "DMI-fungicides: pyridines", "pyrifenox|pyrisoxazole", ""),
    ("3", "DMI-fungicides: pyrimidines", "fenarimol|nuarimol", ""),
    ("3", "DMI-fungicides: imidazoles", "imazalil|oxpoconazole|pefurazoate|prochloraz|triflumizole", ""),
    ("3", "DMI-fungicides: triazoles", "azaconazole|bitertanol|bromuconazole|cyproconazole|difenoconazole|diniconazole|"
     "epoxiconazole|etaconazole|fenbuconazole|fluquinconazole|flusilazole|flutriafol|hexaconazole|imibenconazole|ipconazole|"
     "mefentrifluconazole|metconazole|myclobutanil|penconazole|propiconazole|simeconazole|tebuconazole|tetraconazole|"
     "triadimefon|triadimenol|triticonazole", ""),
    ("3", "DMI-fungicides: triazolinthiones", "prothioconazole", ""),
    ("5", "Amines (\"morpholines\"): morpholines", "aldimorph|dodemorph|fenpropimorph|tridemorph", ""),
    ("5", "Amines (\"morpholines\"): piperidines", "fenpropidin|piperalin", ""),
    ("5", "Amines (\"morpholines\"): spiroketal-amines", "spiroxamine", ""),
    ("17", "KRI-fungicides: hydroxyanilides", "fenhexamid", ""),
    ("17", "KRI-fungicides: amino-pyrazolinone", "fenpyrazamine", ""),
    ("18", "SBI class IV: thiocarbamates", "pyributicarb", "fungicidal and herbicidal activity"),
    ("18", "SBI class IV: allylamines", "naftifine|terbinafine", "medical fungicides only"),
    # H
    ("19", "polyoxins: peptidyl pyrimidine nucleoside", "polyoxin", ""),
    ("40", "CAA-fungicides: cinnamic acid amides", "dimethomorph|flumorph|pyrimorph", ""),
    ("40", "CAA-fungicides: valinamide carbamates", "benthiavalicarb|iprovalicarb|valifenalate", ""),
    ("40", "CAA-fungicides: mandelic acid amides", "mandipropamid", ""),
    ("55", "GWT-1 inhibitors: pyridine carboxylates", "aminopyrifen", ""),
    # I
    ("16.1", "MBI-R: isobenzo-furanone", "fthalide", ""),
    ("16.1", "MBI-R: pyrrolo-quinolinone", "pyroquilon", ""),
    ("16.1", "MBI-R: triazolobenzo-thiazole", "tricyclazole", ""),
    ("16.2", "MBI-D: cyclopropane-carboxamide", "carpropamid", ""),
    ("16.2", "MBI-D: carboxamide", "diclocymet", ""),
    ("16.2", "MBI-D: propionamide", "fenoxanil", ""),
    ("16.3", "MBI-P: trifluoroethyl-carbamate", "tolprocarb", ""),
    # J
    ("57", "RNAi-fungicides: RNA interference mediated target suppressor", "erysichrona", ""),
    # P
    ("P 01", "benzo-thiadiazole (BTH)", "acibenzolar-S-methyl", ""),
    ("P 02", "benzisothiazole", "probenazole", "also antibacterial and antifungal activity"),
    ("P 03", "thiadiazole-carboxamide", "tiadinil|isotianil", ""),
    ("P 04", "natural compound: polysaccharides", "laminarin", ""),
    ("P 05", "plant extract: complex mixture, ethanol extract (anthraquinones, resveratrol)",
     "extract from Reynoutria sachalinensis (giant knotweed)", ""),
    ("P 06", "microbial: bacterial Bacillus spp.", "Bacillus mycoides isolate J", ""),
    ("P 06", "microbial: fungal Saccharomyces spp.", "cell walls of Saccharomyces cerevisiae strain LAS117", ""),
    ("P 07", "phosphonates: ethyl phosphonates", "fosetyl-Al", ""),
    ("P 07", "phosphonates", "phosphorous acid and salts",
     "แถวกลุ่มสาร: ต้นฉบับเขียน 'phosphorous acid and salts' ไม่ได้ระบุชื่อเกลือรายตัว ช่องกลุ่มเคมีว่าง"),
    ("P 08", "isothiazole: isothiazolylmethyl ether", "dichlobentiazox", ""),
    ("P 09", "flagellin peptide: peptide derived from Bacillus thuringiensis flagellin", "Flg22-Bt peptide", ""),
    ("P 10", "natural small molecule metabolite: ascaroside", "ascr#18", ""),
    ("P 11", "plant extract: botanical (plant-derived) lead compound: trimethylglycine (TMG, glycine betaine)",
     "beet extract (Beta vulgaris)", ""),
    # U
    ("27", "cyanoacetamide-oxime", "cymoxanil", ""),
    ("34", "phthalamic acids", "tecloftalam", "(Bactericide)"),
    ("35", "benzotriazines", "triazoxide", ""),
    ("36", "benzene-sulphonamides", "flusulfamide", ""),
    ("37", "pyridazinones", "diclomezine", ""),
    ("U 06", "phenyl-acetamide", "cyflufenamid", ""),
    ("U 12", "guanidines", "dodine", ""),
    ("U 13", "thiazolidine: cyano-methylene-thiazolidines", "flutianil", ""),
    ("U 14", "pyrimidinone-hydrazones", "ferimzone", "previously C5 (FRAC 29)"),
    ("U 16", "4-quinolyl-acetates", "tebufloquin", ""),
    ("U 17", "tetrazolyloximes", "picarbutrazox", ""),
    ("U 18", "glucopyranosyl antibiotics", "validamycin", "previously H3 (FRAC 26)"),
    ("U 19", "nereistoxin analogues", "cartap", "IRAC จัด Cartap hydrochloride เป็นกลุ่ม 14 ในฐานะสารกำจัดแมลง"),
    # NC
    ("NC", "diverse", "mineral oils|organic oils|inorganic salts|material of biological origin",
     "แถวกลุ่มสาร: ต้นฉบับไม่ได้ระบุชื่อสารรายตัว รหัส NC = Not specified (กลไกไม่ทราบ กลุ่มหลากหลาย) resistance not known"),
    # M
    ("M 01", "inorganic (electrophiles): inorganic", "copper (different salts)",
     "แถวกลุ่มสาร: ต้นฉบับไม่ได้ระบุชื่อเกลือทองแดงรายตัว; also applies to organic copper complexes"),
    ("M 02", "inorganic (electrophiles): inorganic", "sulphur", "IRAC จัด Sulfur เป็น UN ในฐานะสารกำจัดแมลงและไร"),
    ("M 03", "dithiocarbamates and relatives (electrophiles): dithio-carbamates and relatives",
     "amobam|ferbam|metiram|propineb|thiram|zinc thiazole|zineb|ziram", ""),
    ("M 03", "dithiocarbamates and relatives (electrophiles): dithio-carbamates and relatives", "mancozeb",
     "IRAC จัด Mancozeb เป็น UN ในฐานะสารกำจัดไร"),
    ("M 03", "dithiocarbamates and relatives (electrophiles): dithio-carbamates and relatives", "maneb", ""),
    ("M 04", "phthalimides (electrophiles): phthalimides", "captan|captafol|folpet", ""),
    ("M 05", "chloronitriles (phthalonitriles): chloronitriles (phthalonitriles)", "chlorothalonil", ""),
    ("M 06", "sulfamides (electrophiles): sulfamides", "dichlofluanid|tolylfluanid", ""),
    ("M 07", "bis-guanidines (membrane disruptors, detergents): bis-guanidines", "guazatine|iminoctadine", ""),
    ("M 08", "triazines (unspecified mechanism): triazines", "anilazine", ""),
    ("M 09", "quinones (anthraquinones) (electrophiles): quinones (anthraquinones)", "dithianon", ""),
    ("M 10", "quinoxalines (electrophiles): quinoxalines", "chinomethionat / quinomethionate",
     "IRAC จัด Chinomethionat เป็น UN ในฐานะสารกำจัดไร"),
    ("M 11", "maleimide (electrophiles): maleimide", "fluoroimide", ""),
    ("M 12", "thiocarbamate (electrophiles): thiocarbamate", "methasulfocarb", "reclassified from U42 in 2018"),
    ("M 13", "inorganic (electrophiles): inorganic", "zinc oxide", ""),
    # BM 01 plant extracts
    ("BM 01", "plant extract: polypeptide (lectin)", "extract from the cotyledons of lupine plantlets (\"BLAD\")", "(previously M12)"),
    ("BM 01", "plant extract: phenols, sesquiterpenes, triterpenoids, coumarins", "extracts from Swinglea glutinosa", ""),
    ("BM 01", "plant extract: terpene hydrocarbons, terpene alcohols and terpene phenols",
     "extract from Melaleuca alternifolia (tea tree oil)|plant oils (mixtures): eugenol, geraniol, thymol", "(previously F7, FRAC Code 46)"),
    # BM 02 microbial
    ("BM 02", "microbial: fungal Trichoderma spp.",
     "Trichoderma atroviride strain I-1237|Trichoderma atroviride strain LU132|Trichoderma atroviride strain SC1|"
     "Trichoderma atroviride strain SKT-1|Trichoderma atroviride strain 77B|Trichoderma atroviride strain K5|"
     "Trichoderma asperellum strain T34|Trichoderma asperellum strain kd|Trichoderma virens strain G-41", _GENUS + "; " + _TRICHO),
    ("BM 02", "microbial: fungal Trichoderma spp.", "Trichoderma afroharzianum strain T-22",
     _GENUS + "; FRAC: nomenclature change from Trichoderma harzianum to Trichoderma afroharzianum; " + _TRICHO),
    ("BM 02", "microbial: fungal Trichoderma spp.", "Trichoderma harzianum",
     "ชื่อเดิม ต้นฉบับเขียนในช่อง comments ว่าเปลี่ยนชื่อเป็น Trichoderma afroharzianum (strain T-22) ไม่ได้ระบุสายพันธุ์อื่นของ T. harzianum; " + _TRICHO),
    ("BM 02", "microbial: fungal Clonostachys spp.", "Clonostachys rosea strain J1446|Clonostachys rosea strain CR-7",
     _GENUS + "; FRAC: nomenclature change from Gliocladium catenulatum to Clonostachys rosea"),
    ("BM 02", "microbial: fungal Clonostachys spp.", "Gliocladium catenulatum",
     "ชื่อเดิมของ Clonostachys rosea ตามช่อง comments ของต้นฉบับ"),
    ("BM 02", "microbial: fungal Coniothyrium spp.", "Coniothyrium minitans strain CON/M/91-08", _GENUS),
    ("BM 02", "microbial: fungal Hanseniaspora spp.", "Hanseniaspora uvarum strain BC18Y", _GENUS),
    ("BM 02", "microbial: fungal Talaromyces spp.", "Talaromyces flavus strain SAY-Y-94-01", _GENUS),
    ("BM 02", "microbial: fungal Saccharomyces spp.", "Saccharomyces cerevisae strain LAS02|Saccharomyces cerevisae strain DDSF623",
     _GENUS + "; สะกด 'cerevisae' ตามต้นฉบับ"),
    ("BM 02", "microbial: bacterial Bacillus spp.",
     "Bacillus amyloliquefaciens strain QST713|Bacillus amyloliquefaciens strain FZB24|Bacillus amyloliquefaciens strain MBI600|"
     "Bacillus amyloliquefaciens strain D747|Bacillus amyloliquefaciens strain F727|Bacillus amyloliquefaciens strain AT-332",
     _GENUS + "; FRAC: Bacillus amyloliquefaciens reclassified from F6, Code 44 in 2020; synonyms for Bacillus amyloliquefaciens are "
     "Bacillus subtilis and B. subtilis var. amyloliquefaciens (previous taxonomic classification)"),
    ("BM 02", "microbial: bacterial Bacillus spp.",
     "Bacillus subtilis strain AFS032321|Bacillus subtilis strain Y1336|Bacillus subtilis strain HAI-0404|Bacillus subtilis strain RTI477",
     _GENUS + "; " + _BSUB),
    ("BM 02", "microbial: bacterial Bacillus spp.", "Bacillus velezensis strain RTI301|Bacillus velezensis strain 11604",
     _GENUS + "; FRAC: synonym for B. subtilis and B. amyloliquefaciens (previous taxonomic classification)"),
    ("BM 02", "microbial: bacterial Erwinia spp. (peptide)", "PHC25279", ""),
    ("BM 02", "microbial: bacterial Gluconobacter spp.", "Gluconobacter cerinus strain BC18B", _GENUS),
    ("BM 02", "microbial: bacterial Pseudomonas spp.",
     "Pseudomonas chlororaphis strain AFS009|Pseudomonas chlororaphis strain MA342|Pseudomonas syringae strain ESC-10", _GENUS),
    ("BM 02", "microbial: bacterial Rhizobium spp.", "Rhizobium vitis strain ARK-1", _GENUS),
    ("BM 02", "microbial: bacterial Streptomyces spp.", "Streptomyces griseovirides strain K61|Streptomyces lydicus strain WYEC108", _GENUS),
    ("BM 02", "microbial: bacterial Streptomyces spp.", "Streptomyces griseofuscus strain M1A1",
     _GENUS + "; ช่องรหัสของแถวนี้เป็นช่องดำแยกที่ไม่มีตัวอักษร จัดเป็น BM 02 ตามหัวข้อหมวด BM Microbial ของหน้านี้ [อนุมาน]"),
    ("BM 02", "microbial: protozoal Willaertia spp.", "Willaertia magna strain C2c Maky",
     _GENUS + "; ช่องรหัสของแถวนี้เป็นช่องดำแยกที่ไม่มีตัวอักษร จัดเป็น BM 02 ตามหัวข้อหมวด BM Microbial ของหน้านี้ [อนุมาน]"),
    # BM 03 purified metabolites
    ("BM 03", "nature-derived or nature-identical single molecules originally derived from plants (or other organisms)",
     "cinnamaldehyde|D-tagatose|choline pelargonate", ""),
]


def frac_groups():
    return [("FRAC", code, "", desc, risk, note) for code, desc, risk, note in FRAC_GROUPS_NEW]


def frac_index():
    rows = []
    for grp, chem, names, note in FRAC_ACTIVES:
        for nm in _n(names):
            rows.append((nm, "FRAC", grp, "", chem, note))
    return rows
