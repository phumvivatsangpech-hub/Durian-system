import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:flutter/widgets.dart';
import 'package:material_ui/material_ui.dart' show GlobalMaterialLocalizations;
import 'package:intl/intl.dart' as intl;

import 'app_localizations_th.dart';

// ignore_for_file: type=lint

/// Callers can lookup localized strings with an instance of AppLocalizations
/// returned by `AppLocalizations.of(context)`.
///
/// Applications need to include `AppLocalizations.delegate()` in their app's
/// `localizationDelegates` list, and the locales they support in the app's
/// `supportedLocales` list. For example:
///
/// ```dart
/// import 'gen/app_localizations.dart';
///
/// return MaterialApp(
///   localizationsDelegates: AppLocalizations.localizationsDelegates,
///   supportedLocales: AppLocalizations.supportedLocales,
///   home: MyApplicationHome(),
/// );
/// ```
///
/// ## Update pubspec.yaml
///
/// Please make sure to update your pubspec.yaml to include the following
/// packages:
///
/// ```yaml
/// dependencies:
///   # Internationalization support.
///   flutter_localizations:
///     sdk: flutter
///   intl: any # Use the pinned version from flutter_localizations
///
///   # Rest of dependencies
/// ```
///
/// ## iOS Applications
///
/// iOS applications define key application metadata, including supported
/// locales, in an Info.plist file that is built into the application bundle.
/// To configure the locales supported by your app, you’ll need to edit this
/// file.
///
/// First, open your project’s ios/Runner.xcworkspace Xcode workspace file.
/// Then, in the Project Navigator, open the Info.plist file under the Runner
/// project’s Runner folder.
///
/// Next, select the Information Property List item, select Add Item from the
/// Editor menu, then select Localizations from the pop-up menu.
///
/// Select and expand the newly-created Localizations item then, for each
/// locale your application supports, add a new item and select the locale
/// you wish to add from the pop-up menu in the Value field. This list should
/// be consistent with the languages listed in the AppLocalizations.supportedLocales
/// property.
abstract class AppLocalizations {
  AppLocalizations(String locale)
    : localeName = intl.Intl.canonicalizedLocale(locale.toString());

  final String localeName;

  static AppLocalizations of(BuildContext context) {
    return Localizations.of<AppLocalizations>(context, AppLocalizations)!;
  }

  static const LocalizationsDelegate<AppLocalizations> delegate =
      _AppLocalizationsDelegate();

  /// A list of this localizations delegate along with the default localizations
  /// delegates.
  ///
  /// Returns a list of localizations delegates containing this delegate along with
  /// GlobalMaterialLocalizations.delegates.
  ///
  /// Additional delegates can be added by appending to this list in
  /// MaterialApp. This list does not have to be used at all if a custom list
  /// of delegates is preferred or required.
  static const List<LocalizationsDelegate<dynamic>> localizationsDelegates =
      <LocalizationsDelegate<dynamic>>[
        delegate,
        ...GlobalMaterialLocalizations.delegates,
      ];

  /// A list of this localizations delegate's supported locales.
  static const List<Locale> supportedLocales = <Locale>[Locale('th')];

  /// S0 app name, two lines on the sign-in screen
  ///
  /// In th, this message translates to:
  /// **'สมุดพ่นยา สวนทุเรียน'**
  String get appTitle;

  /// No description provided for @appTitleLine1.
  ///
  /// In th, this message translates to:
  /// **'สมุดพ่นยา'**
  String get appTitleLine1;

  /// No description provided for @appTitleLine2.
  ///
  /// In th, this message translates to:
  /// **'สวนทุเรียน'**
  String get appTitleLine2;

  /// No description provided for @signInTagline.
  ///
  /// In th, this message translates to:
  /// **'บันทึกการพ่นสาร แนะนำการสลับกลุ่มสาร\nและตรวจสอบสภาพอากาศก่อนพ่น'**
  String get signInTagline;

  /// No description provided for @signInWithGoogle.
  ///
  /// In th, this message translates to:
  /// **'เข้าสู่ระบบด้วย Google'**
  String get signInWithGoogle;

  /// No description provided for @signInPrivacy.
  ///
  /// In th, this message translates to:
  /// **'ข้อมูลของคุณจัดเก็บในบัญชีของคุณเท่านั้น\nแอปใช้ตำแหน่งสวนเพื่อขอข้อมูลพยากรณ์อากาศเท่านั้น'**
  String get signInPrivacy;

  /// No description provided for @signInFailed.
  ///
  /// In th, this message translates to:
  /// **'เข้าสู่ระบบไม่สำเร็จ ตรวจสอบอินเทอร์เน็ตแล้วลองอีกครั้ง'**
  String get signInFailed;

  /// Shown while google-services.json is missing and the local stand-in data layer is used
  ///
  /// In th, this message translates to:
  /// **'โหมดทดลองในเครื่อง ข้อมูลยังไม่ส่งขึ้นบัญชี และจะหายเมื่อปิดแอป'**
  String get localModeBanner;

  /// No description provided for @cautionTitle.
  ///
  /// In th, this message translates to:
  /// **'ก่อนเริ่มใช้งาน'**
  String get cautionTitle;

  /// No description provided for @cautionHeading.
  ///
  /// In th, this message translates to:
  /// **'ข้อควรทราบ'**
  String get cautionHeading;

  /// No description provided for @cautionItem1.
  ///
  /// In th, this message translates to:
  /// **'ข้อมูลในแอปใช้ประกอบการตัดสินใจ ฉลากและคำแนะนำของเจ้าหน้าที่เกษตรมาก่อนเสมอ'**
  String get cautionItem1;

  /// No description provided for @cautionItem2.
  ///
  /// In th, this message translates to:
  /// **'พยากรณ์อากาศอาจคลาดเคลื่อนจากสภาพจริงที่สวน'**
  String get cautionItem2;

  /// No description provided for @cautionItem3.
  ///
  /// In th, this message translates to:
  /// **'หากได้ยินเสียงฟ้าร้อง ให้หยุดปฏิบัติงานและเข้าที่กำบังทันที'**
  String get cautionItem3;

  /// No description provided for @cautionShownOnce.
  ///
  /// In th, this message translates to:
  /// **'ข้อความนี้แสดงครั้งเดียว ดูซ้ำได้จากลิงก์ \"ข้อควรระวัง\" ในแต่ละหน้า'**
  String get cautionShownOnce;

  /// No description provided for @cautionAcknowledge.
  ///
  /// In th, this message translates to:
  /// **'รับทราบ'**
  String get cautionAcknowledge;

  /// No description provided for @cautionLink.
  ///
  /// In th, this message translates to:
  /// **'ข้อควรระวัง'**
  String get cautionLink;

  /// No description provided for @cautionLinkBody.
  ///
  /// In th, this message translates to:
  /// **'ข้อมูลในแอปใช้ประกอบการตัดสินใจเท่านั้น โปรดปฏิบัติตามฉลากและคำแนะนำของเจ้าหน้าที่เกษตร · พยากรณ์อาจคลาดเคลื่อนจากสภาพจริง · หากได้ยินเสียงฟ้าร้อง ให้หยุดปฏิบัติงานและเข้าที่กำบังทันที'**
  String get cautionLinkBody;

  /// No description provided for @farmSetupTitle.
  ///
  /// In th, this message translates to:
  /// **'ตั้งค่าสวน'**
  String get farmSetupTitle;

  /// No description provided for @farmSetupStep.
  ///
  /// In th, this message translates to:
  /// **'ตั้งค่าสวน ({step}/{total})'**
  String farmSetupStep(int step, int total);

  /// No description provided for @farmNameLabel.
  ///
  /// In th, this message translates to:
  /// **'ชื่อสวน'**
  String get farmNameLabel;

  /// No description provided for @farmNameDefault.
  ///
  /// In th, this message translates to:
  /// **'สวนของฉัน'**
  String get farmNameDefault;

  /// No description provided for @farmNameHint.
  ///
  /// In th, this message translates to:
  /// **'พิมพ์ชื่อสวน หรือใช้ชื่อนี้'**
  String get farmNameHint;

  /// No description provided for @next.
  ///
  /// In th, this message translates to:
  /// **'ถัดไป'**
  String get next;

  /// No description provided for @saveFailed.
  ///
  /// In th, this message translates to:
  /// **'บันทึกไม่สำเร็จ โปรดลองอีกครั้ง หากยังไม่ได้ ให้ปิดแล้วเปิดแอปใหม่'**
  String get saveFailed;

  /// No description provided for @navHome.
  ///
  /// In th, this message translates to:
  /// **'หน้าหลัก'**
  String get navHome;

  /// No description provided for @navCalendar.
  ///
  /// In th, this message translates to:
  /// **'ปฏิทิน'**
  String get navCalendar;

  /// No description provided for @navPlan.
  ///
  /// In th, this message translates to:
  /// **'แผน'**
  String get navPlan;

  /// No description provided for @navScout.
  ///
  /// In th, this message translates to:
  /// **'สำรวจ'**
  String get navScout;

  /// No description provided for @navMore.
  ///
  /// In th, this message translates to:
  /// **'เพิ่มเติม'**
  String get navMore;

  /// No description provided for @screenHome.
  ///
  /// In th, this message translates to:
  /// **'สวนของฉัน'**
  String get screenHome;

  /// No description provided for @screenCalendar.
  ///
  /// In th, this message translates to:
  /// **'ปฏิทินงานสวน'**
  String get screenCalendar;

  /// No description provided for @screenPlan.
  ///
  /// In th, this message translates to:
  /// **'วางแผนพ่นสาร'**
  String get screenPlan;

  /// No description provided for @screenScout.
  ///
  /// In th, this message translates to:
  /// **'บันทึกการสำรวจ'**
  String get screenScout;

  /// No description provided for @screenMore.
  ///
  /// In th, this message translates to:
  /// **'เพิ่มเติม'**
  String get screenMore;

  /// No description provided for @screenSprayLog.
  ///
  /// In th, this message translates to:
  /// **'บันทึกการพ่นสาร'**
  String get screenSprayLog;

  /// No description provided for @screenOverview.
  ///
  /// In th, this message translates to:
  /// **'ภาพรวมการพ่นสาร'**
  String get screenOverview;

  /// No description provided for @screenCost.
  ///
  /// In th, this message translates to:
  /// **'ค่าใช้จ่าย'**
  String get screenCost;

  /// No description provided for @screenMyProducts.
  ///
  /// In th, this message translates to:
  /// **'ผลิตภัณฑ์ของฉัน'**
  String get screenMyProducts;

  /// No description provided for @screenGroupAdvice.
  ///
  /// In th, this message translates to:
  /// **'คำแนะนำกลุ่มสาร'**
  String get screenGroupAdvice;

  /// S21 menu row to S19. One of the few places IRAC/FRAC may appear (design doc 3.1)
  ///
  /// In th, this message translates to:
  /// **'กลุ่มสาร (IRAC / FRAC)'**
  String get screenMoaGroups;

  /// No description provided for @screenMoaGroupsTitle.
  ///
  /// In th, this message translates to:
  /// **'กลุ่มสารคืออะไร'**
  String get screenMoaGroupsTitle;

  /// No description provided for @screenPestGallery.
  ///
  /// In th, this message translates to:
  /// **'คลังภาพศัตรูพืช'**
  String get screenPestGallery;

  /// No description provided for @screenSettings.
  ///
  /// In th, this message translates to:
  /// **'การตั้งค่า'**
  String get screenSettings;

  /// No description provided for @screenFeedback.
  ///
  /// In th, this message translates to:
  /// **'แจ้งปัญหา'**
  String get screenFeedback;

  /// No description provided for @settingsTooltip.
  ///
  /// In th, this message translates to:
  /// **'การตั้งค่า'**
  String get settingsTooltip;

  /// No description provided for @homeNextSpray.
  ///
  /// In th, this message translates to:
  /// **'พ่นครั้งถัดไป'**
  String get homeNextSpray;

  /// No description provided for @homeNoPlan.
  ///
  /// In th, this message translates to:
  /// **'ยังไม่มีแผนพ่นสาร'**
  String get homeNoPlan;

  /// No description provided for @homeAddSpray.
  ///
  /// In th, this message translates to:
  /// **'+ บันทึกการพ่นสาร'**
  String get homeAddSpray;

  /// No description provided for @underConstruction.
  ///
  /// In th, this message translates to:
  /// **'หน้านี้อยู่ระหว่างพัฒนา'**
  String get underConstruction;

  /// No description provided for @settingsSectionFarm.
  ///
  /// In th, this message translates to:
  /// **'สวน'**
  String get settingsSectionFarm;

  /// No description provided for @settingsSectionData.
  ///
  /// In th, this message translates to:
  /// **'ข้อมูล'**
  String get settingsSectionData;

  /// No description provided for @settingsFarmName.
  ///
  /// In th, this message translates to:
  /// **'ชื่อสวน'**
  String get settingsFarmName;

  /// No description provided for @settingsRefVersion.
  ///
  /// In th, this message translates to:
  /// **'เวอร์ชันข้อมูลอ้างอิง'**
  String get settingsRefVersion;

  /// No description provided for @signOut.
  ///
  /// In th, this message translates to:
  /// **'ออกจากระบบ'**
  String get signOut;

  /// No description provided for @errorLoadReference.
  ///
  /// In th, this message translates to:
  /// **'เปิดข้อมูลอ้างอิงไม่สำเร็จ โปรดติดตั้งแอปใหม่'**
  String get errorLoadReference;

  /// No description provided for @retry.
  ///
  /// In th, this message translates to:
  /// **'ลองอีกครั้ง'**
  String get retry;
}

class _AppLocalizationsDelegate
    extends LocalizationsDelegate<AppLocalizations> {
  const _AppLocalizationsDelegate();

  @override
  Future<AppLocalizations> load(Locale locale) {
    return SynchronousFuture<AppLocalizations>(lookupAppLocalizations(locale));
  }

  @override
  bool isSupported(Locale locale) =>
      <String>['th'].contains(locale.languageCode);

  @override
  bool shouldReload(_AppLocalizationsDelegate old) => false;
}

AppLocalizations lookupAppLocalizations(Locale locale) {
  // Lookup logic when only language code is specified.
  switch (locale.languageCode) {
    case 'th':
      return AppLocalizationsTh();
  }

  throw FlutterError(
    'AppLocalizations.delegate failed to load unsupported locale "$locale". This is likely '
    'an issue with the localizations generation tool. Please file an issue '
    'on GitHub with a reproducible sample app and the gen-l10n configuration '
    'that was used.',
  );
}
