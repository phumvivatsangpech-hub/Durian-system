# Builds pest_identification.csv and pest_images.csv from data_*.py modules.
import csv, os, sys, importlib.util, glob
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = r"c:\Users\PLE\OneDrive\Desktop\Durian\data"
ID_COLS = ["pest_id","name_th","life_stages_appearance","where_to_look","when_to_look","damage_signs",
           "indirect_signs","look_alikes_and_how_to_tell","field_check_method","source_ids",
           "verification_status","notes"]
IMG_COLS = ["pest_id","file_path","shows","host_plant","photographer_or_owner","license",
            "license_status","source_page_url","accessed_date","identity_check_note","notes"]
ident, imgs = [], []
for f in sorted(glob.glob(os.path.join(HERE, "data_*.py"))):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    ident += getattr(m, "IDENT", []); imgs += getattr(m, "IMAGES", [])
allowed = {"ยืนยันจากแหล่งที่เปิดอ่าน","แหล่งข้อมูลขัดแย้งกัน","จากความจำ ยังไม่ได้ยืนยัน"}
for r in ident:
    assert set(r) <= set(ID_COLS), set(r) - set(ID_COLS)
    assert r["verification_status"] in allowed, r["pest_id"]
for r in imgs:
    assert set(r) <= set(IMG_COLS), set(r) - set(IMG_COLS)
    p = os.path.join(OUT, r["file_path"].replace("/", os.sep))
    assert os.path.exists(p), p
    assert os.path.getsize(p) <= 1_000_000, p
def w(name, cols, rows):
    with open(os.path.join(OUT, name), "w", encoding="utf-8-sig", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=cols); wr.writeheader()
        for r in rows: wr.writerow({c: r.get(c, "") for c in cols})
w("pest_identification.csv", ID_COLS, ident)
w("pest_images.csv", IMG_COLS, imgs)
print(len(ident), "ident rows;", len(imgs), "image rows")
