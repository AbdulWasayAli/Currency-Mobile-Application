# CurrenSee — Currency Converter & Rate Alerts App

> A modern, full-featured currency companion mobile application built with **Flutter** and **Firebase**, providing real-time exchange rates, currency conversion, automated 15-minute rate alerts, market news, PDF export, and a complete user account system — wrapped in a clean gold-themed UI with light & dark mode support.

---

## 📱 App Overview

**CurrenSee** delivers an all-in-one currency tracking and conversion experience:
- Users convert currencies in real time, browse all supported rates, and track conversion history.
- Automated background checks monitor major currencies against **PKR** every **15 minutes** and send push/local alerts.
- Users read currency news & market trends, manage their profile, submit community feedback, and switch seamlessly between Light & Dark themes.

---

## 📦 Download APK (Android)

Try the latest release build of **CurrenSee** on your Android device:

- **Latest Release:** [Download APK from GitHub Releases](https://github.com/AbdulWasayAli/Currency-Mobile-Application/releases/latest)
- **File:** `app-release.apk` (**56.2 MB** / `58,949,026` bytes)
- **Version:** `v1.0.0` (`1.0.0+1` — `versionName`: `1.0.0`, `versionCode`: `1`)
- **Build Date:** December 29, 2026 (`21:20:04 +05:00`)
- **Build Duration:** `87.5s` (`flutter build apk --release`)
- **SHA-256:** `CA9DB8A3329B7927FFB7AB94931CEE2529D1F4809B95309A0AC168DF825D814D`
- **Signing:** `debug` signing config *(demo/testing APK — replace with a release keystore before Play Store distribution)*
- **Platform:** Android *(enable "Install from unknown sources" if prompted)*

> **Note:** `build/` is ignored by Git. Upload `build/app/outputs/flutter-apk/app-release.apk` under **GitHub → Releases → Create a new release** with tag `v1.0.0` so the download link above serves the APK directly.

---

## ✨ Features & Modules

### 1. 🔐 Authentication & Onboarding
- **Onboarding**: First-launch onboarding screens shown once (`seen_onboarding` flag in `shared_preferences`).
- **Email/Password Auth**: Sign Up & Sign In with password validation and friendly error messages.
- **Google Sign-In**: One-tap authentication via Google account.
- **Persistent Session**: Auto-login via `FirebaseAuth.instance.authStateChanges()` (`AuthWrapper`).
- **Password Rules**: Minimum 8 chars, uppercase, lowercase, number, and special character required on sign up.

### 2. 💱 Currency Tools
- **Currency Converter**: Convert between currencies in real time.
- **Currency List**: Browse all supported currencies at a glance.
- **Exchange Rate Information**: View live exchange rates with up-to-date values.
- **Conversion History**: Review and track past currency conversions.
- **PDF Export**: Export and print reports using `pdf` and `printing`.

### 3. 🔔 Rate Alerts & Notifications
- **Automated Rate Checks**: `RateCheckService` runs on startup and every **15 minutes**.
- **Tracked Currencies**: Monitors **USD, EUR, GBP, SAR, AED, CNY** against **PKR**.
- **Dual Notification Layer**: Remote **Firebase Cloud Messaging (FCM)** + local alerts via `flutter_local_notifications`.
- **User Controls**: Toggleable via `master_switch_on` and `rate_alerts_on` preferences in `shared_preferences`.

### 4. 📰 Currency News & Market Trends
- **News Feed**: Dedicated Currency News & Market Trends screen.
- **Article Details**: Full article view inside `NewsDetail_Screen`.
- **External Links**: Open full sources directly via `url_launcher`.

### 5. 👤 User Account & Profile
- **Profile Management**: View and edit display name and profile photo (`image_picker`).
- **Edit Profile & Change Password**: Dedicated account management screens.
- **Cloud Sync**: User data backed by Cloud Firestore.

### 6. 💬 Community & Support
- **Submit Feedback**: Send app feedback and reviews directly to Cloud Firestore.
- **All Feedbacks**: Browse community feedback and reviews.
- **Help Center**: Dedicated User Support & Help Center screen.

### 7. ⚙️ Settings & Theme
- **Dark / Light Mode**: Smooth theme switching persisted via `Provider` + `ThemeProvider`.
- **User Preferences**: Manage app and notification preferences.
- **Brand Palette**: Gold-themed UI (`#C7A729`) defined in `lib/Constants/Constants.dart`.

---

## 📂 Project Folder Structure

```text
curren_see/
├── android/                                  # Native Android build configs, Gradle fixes & manifests
│   ├── build.gradle.kts                      # Enforces minimum compileSdk 34 for subprojects
│   ├── gradle.properties                     # AndroidX, JVM & Flutter migrator flags
│   └── app/
│       ├── build.gradle.kts                  # App ID, Java 17, desugaring, MultiDex & signing
│       └── src/main/AndroidManifest.xml      # App label ("CurrenSee") & POST_NOTIFICATIONS
├── ios/                                      # Native iOS build configs & plists
├── web/                                      # Web platform scaffold
├── windows/                                  # Windows desktop scaffold
├── linux/                                    # Linux desktop scaffold
├── assets/
│   └── logo.jpeg                             # App logo asset
├── screenshots/                              # App UI screenshots displayed in README
│
├── lib/
│   ├── main.dart                             # App entry — Firebase init, FCM, local notifications & RateCheckService
│   ├── firebase_options.dart                 # FlutterFire multi-platform configuration (currensee-636ed)
│   │
│   ├── Constants/
│   │   └── Constants.dart                    # Brand gold, light mode & dark mode color constants
│   │
│   ├── theme/
│   │   ├── App_Theme.dart                    # Light & dark ThemeData definitions
│   │   └── Theme_Provider.dart               # ChangeNotifier for theme switching & persistence
│   │
│   ├── Module/
│   │   ├── currency_model.dart               # Currency data model
│   │   └── NewsArticleModel.dart             # News article data model
│   │
│   └── Screens/
│       ├── on_screen.dart                    # First-launch onboarding slides
│       ├── Login_Screen.dart                 # Email/Password & Google Sign-In
│       ├── Register_Screen.dart              # Account registration with validation
│       ├── Home_Screen.dart                  # Main scaffold (drawer + bottom navigation)
│       ├── HomeTab_Screen.dart               # Home dashboard tab content
│       ├── CurrencyConverter_Screen.dart     # Real-time currency converter
│       ├── Currency_ListScreen.dart          # All supported currencies list
│       ├── ExchangeRate_InformationScreen.dart # Live exchange rate overview
│       ├── CurrencyHistory_Screen.dart       # Conversion history tracker
│       ├── RateAlerts_Screen.dart            # Rate alert configuration & status
│       ├── CurrencyNews_MarketTrends_Screen.dart # Currency news & market trends feed
│       ├── NewsDetail_Screen.dart            # Full news article viewer
│       ├── AppNotifications_Screen.dart      # Notifications management screen
│       ├── UserPreferences_Screen.dart       # App & alert toggle preferences
│       ├── UserSupport_HelpCenter_Screen.dart # Support & help center
│       ├── FeedBack_Screen.dart              # Submit feedback (Firestore)
│       ├── AllFeedbacks_Screen.dart          # View community feedbacks & reviews
│       ├── Profile_Screen.dart               # User profile view
│       ├── EditProfile_Screen.dart           # Edit display name & profile photo
│       └── Changepassword_Screen.dart        # Change account password
│
├── test/
│   └── widget_test.dart                      # Default Flutter counter smoke test
├── firebase.json                             # FlutterFire platform & project mapping
├── .firebaserc                               # Default Firebase project alias
├── pubspec.yaml                              # Version (1.0.0+1), dependencies & assets
└── README.md
```

---

## ⚙️ Tech Stack & Key Libraries

| Category | Technology |
|---|---|
| **Framework** | Flutter (Dart `^3.10.1`) |
| **Backend** | Firebase Auth, Cloud Firestore |
| **Push Notifications** | Firebase Cloud Messaging (`firebase_messaging: ^15.0.0`) + `flutter_local_notifications: ^18.0.1` |
| **State Management** | `provider: ^6.1.5+1` |
| **HTTP / Networking** | `http: ^1.6.0` |
| **Google Sign-In** | `google_sign_in` |
| **PDF Export** | `pdf: ^3.10.7` + `printing: ^5.12.0` |
| **Image Picker** | `image_picker: ^1.2.1` |
| **Permissions** | `permission_handler: ^11.3.0` |
| **Formatting** | `intl: ^0.19.0` |
| **External Links** | `url_launcher: ^6.2.1` |
| **Local Storage** | `shared_preferences: ^2.2.2` |
| **Icons** | `cupertino_icons: ^1.0.8` |
| **Dev Tools** | `flutter_lints: ^6.0.0`, `flutter_launcher_icons: ^0.13.1`, `flutter_test` |

---

## 🚀 How to Run (Step-by-Step)

### Prerequisites
- **Flutter SDK** compatible with Dart `^3.10.1` — verify with `flutter --version`
- **Android Studio** (with Java 17) or **VS Code** with Flutter & Dart plugins
- **Connected Android Device** or Emulator/Simulator

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/AbdulWasayAli/Currency-Mobile-Application.git
cd Currency-Mobile-Application

# 2. Install dependencies
flutter pub get

# 3. Verify Firebase configuration files are present:
#    android/app/google-services.json
#    lib/firebase_options.dart

# 4. Check connected devices
flutter devices

# 5. Run the app
flutter run

# 6. Build release APK
flutter build apk --release

# Optional: Split APKs (smaller per-ABI size)
flutter build apk --split-per-abi

# Optional: Android App Bundle (for Google Play)
flutter build appbundle --release
```

---

## 🔥 Firebase Services Used

| Service | Purpose |
|---|---|
| **Firebase Auth** | Email/Password login, Google Sign-In, persistent auth state |
| **Cloud Firestore** | User profiles, community feedback & app data |
| **Firebase Cloud Messaging (FCM)** | Remote push notifications & background message handler |

- **Firebase Project ID:** `currensee-636ed`
- **Configured Platforms:** Android, iOS, Web, Windows *(Linux not configured in `firebase.json`)*
- To reconfigure with your own Firebase project:

```bash
flutterfire configure
```

---

## 🌐 Currency API & Notifications

### Live Exchange Rate API
Free, open-source API (no API key required):
```text
https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/pkr.json
```

### Notification Layer
| Type | Usage |
|---|---|
| **FCM** | Remote push notifications via `_firebaseMessagingBackgroundHandler` |
| **Local Alerts** | `RateCheckService` checks **USD, EUR, GBP, SAR, AED, CNY** vs **PKR** every **15 minutes** |

- **Android Channel ID:** `high_importance_channel` (`High Importance Notifications`)
- **Snapshot Storage:** Previous rates saved under `previous_rates` in `shared_preferences`
- **Permission:** `android.permission.POST_NOTIFICATIONS`

---

## 🎨 App Theme Palette

Defined in `lib/Constants/Constants.dart`:

| Token | Hex |
|---|---|
| Primary Gold (`gold`) | `#C7A729` |
| Gold Dark (`goldDark`) | `#B8941F` |
| Gold Light (`goldLight`) | `#D4B84A` |
| Light Background (`lightBg`) | `#F5F0E8` |
| Dark Background (`darkBg`) | `#0D0D0D` |
| Dark Card (`darkCard`) | `#1E1E1E` |

---

## 🖼️ App Screenshots

### Core App Flow

<table>
  <tr>
    <td align="center"><b>Onboarding</b><br/><img src="screenshots/01_onboarding.jpg" width="220" alt="Onboarding Screen"/></td>
    <td align="center"><b>Login</b><br/><img src="screenshots/02_login.jpg" width="220" alt="Login Screen"/></td>
    <td align="center"><b>Home Dashboard</b><br/><img src="screenshots/03_home.jpg" width="220" alt="Home Dashboard Screen"/></td>
  </tr>
  <tr>
    <td align="center"><b>Currency Converter</b><br/><img src="screenshots/04_converter.jpg" width="220" alt="Currency Converter Screen"/></td>
    <td align="center"><b>Currency List (339+)</b><br/><img src="screenshots/05_currency_list.jpg" width="220" alt="Currency List Screen"/></td>
    <td align="center"><b>30-Day Trend Chart</b><br/><img src="screenshots/06_exchange_rate_info.jpg" width="220" alt="Exchange Rate Info Screen"/></td>
  </tr>
  <tr>
    <td align="center"><b>Rate History Report (PDF)</b><br/><img src="screenshots/07_pdf_report.jpg" width="220" alt="Rate History PDF Report"/></td>
    <td align="center"><b>Rate Alerts</b><br/><img src="screenshots/08_rate_alerts.jpg" width="220" alt="Rate Alerts Screen"/></td>
    <td align="center"><b>Live Notifications</b><br/><img src="screenshots/09_notifications.jpg" width="220" alt="Notifications Screen"/></td>
  </tr>
</table>

### News, Community & Support

<table>
  <tr>
    <td align="center"><b>News &amp; Market Trends</b><br/><img src="screenshots/10_news_trends.jpg" width="220" alt="News and Market Trends"/></td>
    <td align="center"><b>User Reviews</b><br/><img src="screenshots/11_reviews.jpg" width="220" alt="User Reviews Screen"/></td>
    <td align="center"><b>Help &amp; Support</b><br/><img src="screenshots/12_help_support.jpg" width="220" alt="Help and Support Screen"/></td>
  </tr>
</table>

### Light Mode vs Dark Mode

<table>
  <tr>
    <td align="center"><b>Profile — Light Mode</b><br/><img src="screenshots/13_profile_light.jpg" width="240" alt="Profile Light Mode"/></td>
    <td align="center"><b>Profile — Dark Mode</b><br/><img src="screenshots/14_profile_dark.jpg" width="240" alt="Profile Dark Mode"/></td>
  </tr>
</table>

---

## 📸 App Screens Summary

| Screen | Category | Description |
|---|---|---|
| OnScreen | Auth | First-launch onboarding slides (shown once) |
| Login / Register | Auth | Email/Password & Google Sign-In with validation |
| Home Screen & Home Tab | Main | Main scaffold with drawer, bottom nav & overview |
| Currency Converter | Currency | Convert between currencies in real time |
| Currency List | Currency | Browse supported currencies |
| Exchange Rate Info | Currency | Live exchange rates at a glance |
| Conversion History | Currency | Track past conversions |
| Rate Alerts | Alerts | Manage 15-minute rate change alerts |
| News & Market Trends | News | Browse currency news & market insights |
| News Detail | News | Read full article & open external links |
| App Notifications | Settings | Manage notification preferences & alerts |
| User Preferences | Settings | Master alert switches & app settings |
| Support & Help Center | Support | Help resources and user support |
| Feedback / All Feedbacks | Community | Submit feedback & browse community reviews |
| Profile / Edit Profile | Account | View & update display name and photo |
| Change Password | Account | Update account password |

---

## 🛠️ Android Build Config & Notes

- **`android/app/build.gradle.kts`**: `applicationId: com.example.curren_see`, Java/Kotlin `17`, `coreLibraryDesugaring` (`desugar_jdk_libs:2.1.4`), `multiDexEnabled = true`, release signing currently set to `debug`.
- **`android/build.gradle.kts`**: Enforces minimum `compileSdk 34` for Android subprojects (fixes `android:attr/lStar not found` in plugins like `printing`).
- **`android/gradle.properties`**: `android.useAndroidX=true`, `android.builtInKotlin=false`, `android.newDsl=false`.
- **Launcher Icon Asset Note**: `pubspec.yaml` references `assets/logo.png` under `flutter_launcher_icons`, while `assets/` currently contains `logo.jpeg`.
- **Tests Note**: `test/widget_test.dart` currently contains the default Flutter counter smoke test.
- **Firebase Functions Note**: `firebase.json` declares a `functions` block pointing to `functions/`, which is not included in this repository.

---

## 👨‍💻 Developer

**Abdul Wasay Ali**
GitHub: [@AbdulWasayAli](https://github.com/AbdulWasayAli)
