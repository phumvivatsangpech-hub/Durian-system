// ignore: unused_import
import 'package:intl/intl.dart' as intl;

import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for Thai (`th`).
class AppLocalizationsTh extends AppLocalizations {
  AppLocalizationsTh([String locale = 'th']) : super(locale);

  @override
  String get appTitle => 'สมุดพ่นยา สวนทุเรียน';

  @override
  String get appTitleLine1 => 'สมุดพ่นยา';

  @override
  String get appTitleLine2 => 'สวนทุเรียน';

  @override
  String get signInTagline =>
      'บันทึกการพ่นสาร แนะนำการสลับกลุ่มสาร\nและตรวจสอบสภาพอากาศก่อนพ่น';

  @override
  String get signInWithGoogle => 'เข้าสู่ระบบด้วย Google';

  @override
  String get signInPrivacy =>
      'ข้อมูลของคุณจัดเก็บในบัญชีของคุณเท่านั้น\nแอปใช้ตำแหน่งสวนเพื่อขอข้อมูลพยากรณ์อากาศเท่านั้น';

  @override
  String get signInFailed =>
      'เข้าสู่ระบบไม่สำเร็จ ตรวจสอบอินเทอร์เน็ตแล้วลองอีกครั้ง';

  @override
  String get localModeBanner =>
      'โหมดทดลองในเครื่อง ข้อมูลยังไม่ส่งขึ้นบัญชี และจะหายเมื่อปิดแอป';

  @override
  String get cautionTitle => 'ก่อนเริ่มใช้งาน';

  @override
  String get cautionHeading => 'ข้อควรทราบ';

  @override
  String get cautionItem1 =>
      'ข้อมูลในแอปใช้ประกอบการตัดสินใจ ฉลากและคำแนะนำของเจ้าหน้าที่เกษตรมาก่อนเสมอ';

  @override
  String get cautionItem2 => 'พยากรณ์อากาศอาจคลาดเคลื่อนจากสภาพจริงที่สวน';

  @override
  String get cautionItem3 =>
      'หากได้ยินเสียงฟ้าร้อง ให้หยุดปฏิบัติงานและเข้าที่กำบังทันที';

  @override
  String get cautionShownOnce =>
      'ข้อความนี้แสดงครั้งเดียว ดูซ้ำได้จากลิงก์ \"ข้อควรระวัง\" ในแต่ละหน้า';

  @override
  String get cautionAcknowledge => 'รับทราบ';

  @override
  String get cautionLink => 'ข้อควรระวัง';

  @override
  String get cautionLinkBody =>
      'ข้อมูลในแอปใช้ประกอบการตัดสินใจเท่านั้น โปรดปฏิบัติตามฉลากและคำแนะนำของเจ้าหน้าที่เกษตร · พยากรณ์อาจคลาดเคลื่อนจากสภาพจริง · หากได้ยินเสียงฟ้าร้อง ให้หยุดปฏิบัติงานและเข้าที่กำบังทันที';

  @override
  String get farmSetupTitle => 'ตั้งค่าสวน';

  @override
  String farmSetupStep(int step, int total) {
    return 'ตั้งค่าสวน ($step/$total)';
  }

  @override
  String get farmNameLabel => 'ชื่อสวน';

  @override
  String get farmNameDefault => 'สวนของฉัน';

  @override
  String get farmNameHint => 'พิมพ์ชื่อสวน หรือใช้ชื่อนี้';

  @override
  String get next => 'ถัดไป';

  @override
  String get saveFailed =>
      'บันทึกไม่สำเร็จ โปรดลองอีกครั้ง หากยังไม่ได้ ให้ปิดแล้วเปิดแอปใหม่';

  @override
  String get navHome => 'หน้าหลัก';

  @override
  String get navCalendar => 'ปฏิทิน';

  @override
  String get navPlan => 'แผน';

  @override
  String get navScout => 'สำรวจ';

  @override
  String get navMore => 'เพิ่มเติม';

  @override
  String get screenHome => 'สวนของฉัน';

  @override
  String get screenCalendar => 'ปฏิทินงานสวน';

  @override
  String get screenPlan => 'วางแผนพ่นสาร';

  @override
  String get screenScout => 'บันทึกการสำรวจ';

  @override
  String get screenMore => 'เพิ่มเติม';

  @override
  String get screenSprayLog => 'บันทึกการพ่นสาร';

  @override
  String get screenOverview => 'ภาพรวมการพ่นสาร';

  @override
  String get screenCost => 'ค่าใช้จ่าย';

  @override
  String get screenMyProducts => 'ผลิตภัณฑ์ของฉัน';

  @override
  String get screenGroupAdvice => 'คำแนะนำกลุ่มสาร';

  @override
  String get screenMoaGroups => 'กลุ่มสาร (IRAC / FRAC)';

  @override
  String get screenMoaGroupsTitle => 'กลุ่มสารคืออะไร';

  @override
  String get screenPestGallery => 'คลังภาพศัตรูพืช';

  @override
  String get screenSettings => 'การตั้งค่า';

  @override
  String get screenFeedback => 'แจ้งปัญหา';

  @override
  String get settingsTooltip => 'การตั้งค่า';

  @override
  String get homeNextSpray => 'พ่นครั้งถัดไป';

  @override
  String get homeNoPlan => 'ยังไม่มีแผนพ่นสาร';

  @override
  String get homeAddSpray => '+ บันทึกการพ่นสาร';

  @override
  String get underConstruction => 'หน้านี้อยู่ระหว่างพัฒนา';

  @override
  String get settingsSectionFarm => 'สวน';

  @override
  String get settingsSectionData => 'ข้อมูล';

  @override
  String get settingsFarmName => 'ชื่อสวน';

  @override
  String get settingsRefVersion => 'เวอร์ชันข้อมูลอ้างอิง';

  @override
  String get signOut => 'ออกจากระบบ';

  @override
  String get errorLoadReference =>
      'เปิดข้อมูลอ้างอิงไม่สำเร็จ โปรดติดตั้งแอปใหม่';

  @override
  String get retry => 'ลองอีกครั้ง';
}
