# ขั้นตอนที่เจ้าของต้องทำเอง ก่อน dev เริ่มเขียนแอป (ช่วง 0)

- ผู้เขียน: dev วันที่ 11 ธันวาคม 2569
- ทำไมต้องเป็นเจ้าของ: ทุกข้อในไฟล์นี้ใช้บัญชี Google ของเจ้าของ หรือติดตั้งโปรแกรมลงเครื่อง dev จึงไม่ทำแทน
- ใช้เวลาโดยประมาณ: ส่วน ก ราว 1–2 ชั่วโมง (ดาวน์โหลดหลาย GB) ส่วน ข ถึง ง ราว 30 นาที
- เสร็จแล้วบอก dev ว่า "ทำครบแล้ว" พร้อมแจ้งข้อ ง ข้อ 4 dev จะเริ่มช่วง 0 ต่อได้ทันที

ผลตรวจเครื่องวันที่ 11 ธ.ค. 2569: **ยังไม่มี Flutter, ยังไม่มี Android SDK, ยังไม่มี Java (JDK)** (คำสั่ง `flutter --version` ไม่รู้จัก และไม่พบโฟลเดอร์ Android SDK) มี Git, Python และ Node อยู่แล้ว

---

## ก. ติดตั้งเครื่องมือบนเครื่องนี้

ให้ใช้รุ่นล่าสุดจากหน้าเว็บทางการในวันที่ติดตั้ง ไม่ต้องหาเลขรุ่นเอง

1. ติดตั้ง **Android Studio** จาก developer.android.com/studio
   - ตอนติดตั้งครั้งแรก กด Next ตามค่าเริ่มต้น โปรแกรมจะโหลด Android SDK และ Java ที่ต้องใช้มาให้เอง
   - เปิด Android Studio > More Actions > SDK Manager > แท็บ SDK Tools ติ๊ก "Android SDK Command-line Tools" แล้วกด OK
2. ติดตั้ง **Flutter** ตามหน้า docs.flutter.dev/get-started/install เลือก Windows > Android
   - แตกไฟล์ไว้ที่ `C:\src\flutter` (อย่าไว้ใน OneDrive หรือ Program Files เพราะมีปัญหาเรื่องสิทธิ์และการซิงก์)
   - เพิ่ม `C:\src\flutter\bin` ใน Path ของ Windows (ค้น "Edit environment variables for your account" > Path > New)
3. ติดตั้งปลั๊กอิน Flutter ใน Android Studio: File > Settings > Plugins ค้น "Flutter" กด Install (Dart จะติดมาด้วย)
4. ปิดแล้วเปิดหน้าต่างคำสั่ง (PowerShell) ใหม่ แล้วพิมพ์ทีละบรรทัด
   ```
   flutter --version
   flutter doctor --android-licenses
   flutter doctor
   ```
   - บรรทัดที่สองจะถามหลายข้อ พิมพ์ `y` แล้ว Enter ทุกข้อ
   - บรรทัดที่สามต้องเห็นเครื่องหมายถูกที่ "Flutter" และ "Android toolchain" ส่วน "Chrome" "Visual Studio" ไม่ต้องสนใจ (แอปนี้ทำเฉพาะ Android)
5. สร้างเครื่องจำลอง: Android Studio > More Actions > Virtual Device Manager > Create Device เลือก Pixel รุ่นใดก็ได้ > เลือก Android รุ่นล่าสุดที่แนะนำ > Finish
6. (ทำทีหลังได้) เปิดโหมดนักพัฒนาบนโทรศัพท์ Samsung ที่จะทดสอบ: การตั้งค่า > เกี่ยวกับโทรศัพท์ > ข้อมูลซอฟต์แวร์ > แตะ "หมายเลขรุ่นสร้าง" 7 ครั้ง > กลับไปที่ ตัวเลือกสำหรับนักพัฒนา > เปิด "การดีบัก USB"

ส่ง dev: ผลของ `flutter doctor` ทั้งหน้า (ถ่ายภาพหน้าจอหรือคัดลอกข้อความ)

---

## ข. สร้างโปรเจกต์ Firebase (ฟรี ไม่ต้องผูกบัตร)

1. เข้า console.firebase.google.com ด้วยบัญชี Google ของเจ้าของ (บัญชีที่จะเป็นเจ้าของข้อมูลสวน)
2. กด "สร้างโปรเจกต์" (Create a project) ตั้งชื่อเช่น `durian-spray-book`
   - Google Analytics: **ปิด** (แอปไม่ใช้ และลดการส่งข้อมูลออกนอกเครื่อง)
3. ตรวจว่าแพ็กเกจเป็น **Spark (ไม่มีค่าใช้จ่าย)** ที่มุมล่างซ้าย ถ้ามีหน้าขอให้อัปเกรดเป็น Blaze หรือใส่บัตร **ให้ปฏิเสธ** แอปออกแบบให้ใช้ Spark เท่านั้น
4. เปิดการเข้าระบบด้วย Google: เมนูซ้าย Build > Authentication > Get started > แท็บ Sign-in method > Google > เปิดสวิตช์ Enable > เลือกอีเมลสำหรับติดต่อ (Support email) > Save
5. สร้างฐานข้อมูล: Build > Firestore Database > Create database
   - ตำแหน่ง (location): เลือก `asia-southeast1 (Singapore)` ใกล้ไทยที่สุด **เปลี่ยนภายหลังไม่ได้**
   - โหมด: เลือก **Production mode** (ปิดไว้ก่อน dev จะส่งกฎความปลอดภัยให้วางในข้อ ง)
6. ห้ามเปิด Cloud Storage (ต้องใช้แพ็กเกจเสียเงิน รูปในแอปเก็บใน Firestore แทน)

---

## ค. ลงทะเบียนแอป Android และลายนิ้วมือ SHA-1

**ชื่อแพ็กเกจ (package name)** ที่ dev เสนอ: `th.durian.spraybook`
ชื่อนี้ใช้ตลอดอายุแอป และต้องตรงกันทั้งใน Firebase และในโค้ด ถ้าเจ้าของอยากใช้ชื่ออื่น (เช่น จะขายในชื่อบริษัท) ให้บอก dev ก่อนทำข้อนี้ รูปแบบคือตัวพิมพ์เล็กภาษาอังกฤษ คั่นด้วยจุด อย่างน้อย 2 ส่วน

1. หน้าภาพรวมโปรเจกต์ Firebase > กดไอคอน Android (Add app)
2. ใส่ Android package name = `th.durian.spraybook` ชื่อเล่นแอป = `สมุดพ่นยา` (ช่อง SHA-1 ข้ามไปก่อนได้) > Register app
3. ดาวน์โหลดไฟล์ **`google-services.json`** แล้ววางไว้ที่
   `c:\Users\PLE\OneDrive\Desktop\Durian\app\android\app\google-services.json`
   (ถ้าโฟลเดอร์ `android` ยังไม่มี ให้เก็บไฟล์ไว้ที่ `c:\Users\PLE\OneDrive\Desktop\Durian\app\` ก่อน dev จะย้ายให้หลังสร้างโปรเจกต์) ขั้นที่เหลือในหน้านั้น (แก้ Gradle) กด Next ข้ามได้ dev ทำในโค้ดเอง
4. **ลายนิ้วมือสำหรับทดสอบ (debug)**: หลังข้อ ก เสร็จ เปิด PowerShell พิมพ์
   ```
   & "D:\Android\Android Studio\jbr\bin\keytool.exe" -list -v -keystore "$env:USERPROFILE\.android\debug.keystore" -alias androiddebugkey -storepass android -keypass android
   ```
   ถ้าขึ้นว่าไม่มีไฟล์ debug.keystore ให้รอ dev รันแอปบนเครื่องจำลองครั้งแรกก่อน (ไฟล์จะถูกสร้างเอง) แล้วค่อยพิมพ์ใหม่
   คัดลอกบรรทัด `SHA1:` และ `SHA256:` ไปใส่ที่ Firebase > ไอคอนเฟือง > Project settings > แอป Android > Add fingerprint (ใส่ทั้งสองค่า)
5. **ลายนิ้วมือสำหรับ APK ที่ส่งให้ผู้ใช้ (release)**: สร้างกุญแจเซ็นแอป 1 ชุด
   ```
   & "D:\Android\Android Studio\jbr\bin\keytool.exe" -genkey -v -keystore "$env:USERPROFILE\durian-release.jks" -keyalg RSA -keysize 2048 -validity 10000 -alias release
   ```
   - โปรแกรมจะถามรหัสผ่าน (ตั้งเอง จดไว้ในที่ปลอดภัย **ห้ามส่งให้ dev ทางแชท และห้ามใส่ในโค้ด**) และชื่อ หน่วยงาน (ใส่หรือกด Enter ข้ามได้)
   - **สำรองไฟล์ `durian-release.jks` และรหัสผ่านไว้นอกเครื่อง** (เช่น แฟลชไดรฟ์ หรือ Google Drive ส่วนตัว) ถ้าไฟล์นี้หาย แอปที่ลงในเครื่องผู้ใช้จะอัปเดตทับไม่ได้ ต้องลบแล้วลงใหม่ (ข้อมูลไม่หายเพราะอยู่ใน Firebase)
   - ห้ามวางไฟล์นี้ในโฟลเดอร์ `Durian` (โฟลเดอร์นี้อยู่ใน git และ OneDrive)
   - ดูลายนิ้วมือ: พิมพ์คำสั่งในข้อ 4 แต่เปลี่ยน keystore เป็น `"$env:USERPROFILE\durian-release.jks"` alias เป็น `release` และตัด `-storepass ... -keypass ...` ออก (โปรแกรมจะถามรหัสผ่าน) แล้วใส่ SHA1 และ SHA256 ใน Firebase เพิ่มอีกชุด
6. ถ้าเพิ่มลายนิ้วมือหลังดาวน์โหลด google-services.json แล้ว ให้ดาวน์โหลดไฟล์ใหม่จาก Project settings ทับไฟล์เดิม

---

## ง. หลังทำเสร็จ

1. กฎความปลอดภัยของ Firestore (ไฟล์พร้อมแล้ว 11 ธ.ค. 2569: `app/firestore.rules`) เจ้าของวางเอง dev ไม่ deploy
   1. เปิดไฟล์ `c:\Users\PLE\OneDrive\Desktop\Durian\app\firestore.rules` ด้วย Notepad > Ctrl+A > Ctrl+C
   2. console.firebase.google.com > โปรเจกต์ durian-spraybook > Build > Firestore Database > แท็บ **Rules**
   3. คลิกในช่องข้อความ > Ctrl+A > วาง (Ctrl+V) แทนของเดิมทั้งหมด > กด **Publish** (ถ้ามีตัวแดงขึ้น ให้ถ่ายหน้าจอส่ง dev อย่ากด Publish)
   4. ตรวจด้วย **Rules Playground** (ปุ่มบนแท็บ Rules): เลือก get, path `farms/test`, ไม่ติ๊ก Authenticated > Run ต้องได้ **Denied** (คนที่ไม่ได้เข้าระบบอ่านไม่ได้)
2. อย่าแชร์ `google-services.json` ในที่สาธารณะ (ไม่ใช่รหัสผ่าน แต่ไม่ควรเผยแพร่) ส่วน keystore และรหัสผ่านต้องไม่เข้า git เลย dev จะใส่ชื่อไฟล์เหล่านี้ใน `.gitignore`
3. แอปเก็บข้อมูลการพ่นสาร ตำแหน่งสวน และรูป ไว้ในโปรเจกต์ Firebase ของเจ้าของเท่านั้น ไม่ส่งไปที่อื่น นอกจากพยากรณ์อากาศ (ส่งพิกัดสวนไป Open-Meteo) และแผนที่ (โหลดภาพแผนที่จาก OpenStreetMap)
4. แจ้ง dev 3 เรื่อง: (1) ผล `flutter doctor` (2) ใช้ชื่อแพ็กเกจ `th.durian.spraybook` หรือชื่ออื่น (3) วาง google-services.json แล้วที่ไหน ไม่ต้องส่ง SHA-1 รหัสผ่าน หรือไฟล์ keystore มา

## เช็กลิสต์

- [ ] ก4 `flutter doctor` ถูกที่ Flutter และ Android toolchain
- [ ] ก5 มีเครื่องจำลอง Android
- [ ] ข2 สร้างโปรเจกต์ Firebase (ปิด Analytics) แพ็กเกจ Spark
- [ ] ข4 เปิด Google sign-in
- [ ] ข5 สร้าง Firestore ที่ asia-southeast1 แบบ Production mode
- [ ] ค3 วาง google-services.json
- [ ] ค4 ใส่ SHA-1/SHA-256 ของ debug
- [ ] ค5 สร้าง release keystore สำรองไว้นอกเครื่อง ใส่ SHA-1/SHA-256 ของ release
- [ ] ง4 แจ้ง dev
