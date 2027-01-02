<p align="center">
  <img src="screenshots/banner.jpg" alt="CurrenSee — Currency Converter &amp; Rate Alerts" width="100%" />
</p>

<p align="center">
  <b>Real-time exchange rates, instant conversion &amp; smart rate alerts — in one beautifully crafted Flutter app.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Flutter-02569B?style=for-the-badge&amp;logo=flutter&amp;logoColor=white" alt="Flutter" />
  <img src="https://img.shields.io/badge/Dart-0175C2?style=for-the-badge&amp;logo=dart&amp;logoColor=white" alt="Dart" />
  <img src="https://img.shields.io/badge/Firebase-FFCA28?style=for-the-badge&amp;logo=firebase&amp;logoColor=black" alt="Firebase" />
  <img src="https://img.shields.io/badge/Android-3DDC84?style=for-the-badge&amp;logo=android&amp;logoColor=white" alt="Android" />
  <img src="https://img.shields.io/badge/Version-1.0.0-B8941F?style=for-the-badge&amp;labelColor=17171A" alt="Version 1.0.0" />
  <img src="https://img.shields.io/badge/UI-Light%20%26%20Dark-B8941F?style=for-the-badge&amp;labelColor=17171A" alt="Light and Dark Mode" />
</p>

<p align="center">
  <a href="#screenshots"><b>Screenshots</b></a> &nbsp;·&nbsp;
  <a href="#features"><b>Features</b></a> &nbsp;·&nbsp;
  <a href="#download"><b>Download</b></a> &nbsp;·&nbsp;
  <a href="#tech-stack"><b>Tech Stack</b></a> &nbsp;·&nbsp;
  <a href="#getting-started"><b>Getting Started</b></a>
</p>

<p align="center">
  <b>CurrenSee</b> is a modern, full-featured currency companion built with <b>Flutter</b> and <b>Firebase</b>.
  It combines real-time exchange rates, instant currency conversion, automated 15-minute rate alerts,
  market news, PDF export and a complete user account system — wrapped in a clean gold-themed UI
  with light &amp; dark mode support.
</p>

---

## Screenshots

> Every screen, grouped into quick visual tours — click any image to open it full-size.
> Raw device captures live in [`screenshots/raw/`](screenshots/raw).

<img src="screenshots/core_experience.jpg" alt="CurrenSee core experience — onboarding, login and home dashboard" width="100%" />

<img src="screenshots/currency_tools.jpg" alt="CurrenSee currency tools — converter, 339+ currency list and exchange rate info" width="100%" />

<img src="screenshots/alerts_insights.jpg" alt="CurrenSee alerts and insights — PDF rate history report, rate alerts and live notifications" width="100%" />

<img src="screenshots/news_community.jpg" alt="CurrenSee news and community — market trends, user reviews and help &amp; support" width="100%" />

<img src="screenshots/themes.jpg" alt="CurrenSee profile screen in light mode and dark mode" width="100%" />

---

## Features

### 01 · Authentication & Onboarding
- **Onboarding** — first-launch onboarding screens shown once via the `seen_onboarding` flag in `shared_preferences`.
- **Email & Password Auth** — sign up and sign in with password validation and friendly error messages.
- **Google Sign-In** — one-tap authentication with a Google account.
- **Persistent Session** — auto-login via `FirebaseAuth.instance.authStateChanges()` (`AuthWrapper`).
- **Password Rules** — minimum 8 characters with uppercase, lowercase, number and special character required on sign-up.

### 02 · Currency Tools
- **Currency Converter** — convert between currencies in real time.
- **Currency List** — browse 339+ supported currencies at a glance.
- **Exchange Rate Information** — view live exchange rates with up-to-date values and 30-day trend charts.
- **Conversion History** — review and track past currency conversions.
- **PDF Export** — export and print reports using `pdf` and `printing`.

### 03 · Rate Alerts & Notifications
- **Automated Rate Checks** — `RateCheckService` runs on startup and every **15 minutes**.
- **Tracked Currencies** — monitors **USD, EUR, GBP, SAR, AED, CNY** against **PKR**.
- **Dual Notification Layer** — remote **Firebase Cloud Messaging (FCM)** + local alerts via `flutter_local_notifications`.
- **User Controls** — toggleable via `master_switch_on` and `rate_alerts_on` preferences in `shared_preferences`.

### 04 · News & Market Trends
- **News Feed** — dedicated Currency News & Market Trends screen.
- **Article Details** — full article view inside `NewsDetail_Screen`.
- **External Links** — open full sources directly via `url_launcher`.

### 05 · Account & Profile
- **Profile Management** — view and edit display name and profile photo (`image_picker`).
- **Edit Profile & Change Password** — dedicated account management screens.
- **Cloud Sync** — user data backed by Cloud Firestore.

### 06 · Community & Support
- **Submit Feedback** — send app feedback and reviews directly to Cloud Firestore.
- **All Feedbacks** — browse community feedback and reviews.
- **Help Center** — dedicated User Support & Help Center screen.

### 07 · Settings & Theme
- **Dark / Light Mode** — smooth theme switching persisted via `Provider` + `ThemeProvider`.
- **User Preferences** — manage app and notification preferences.
- **Brand Palette** — gold-themed UI (`#C7A729`) defined in `lib/Constants/Constants.dart`.

---

## Download

<p align="center">
  <a href="https://github.com/AbdulWasayAli/Currency-Mobile-Application/releases/latest">
    <img src="https://img.shields.io/badge/Download_APK-v1.0.0-B8941F?style=for-the-badge&amp;labelColor=17171A&amp;logo=android&amp;logoColor=white" alt="Download CurrenSee APK v1.0.0" />
  </a>
</p>

Try the latest release build of **CurrenSee** on your Android device:

| Release | Details |
| :--- | :--- |
| **Download** | [`app-release.apk`](https://github.com/AbdulWasayAli/Currency-Mobile-Application/releases/latest) · **56.2 MB** (`58,949,026` bytes) |
| **Version** | `v1.0.0` · build `1.0.0+1` (`versionName: 1.0.0`, `versionCode: 1`) |
| **Platform** | Android — enable *"Install from unknown sources"* if prompted |
| **Build date** | December 29, 2026 (`21:20:04 +05:00`) · duration `87.5s` |
| **Build command** | `flutter build apk --release` |
| **Signing** | `debug` signing config — demo/testing APK; use a release keystore before Play Store distribution |

<details>
<summary><b>SHA-256 checksum &amp; release upload note</b></summary>

<br />

```text
CA9DB8A3329B7927FFB7AB94931CEE2529D1F4809B95309A0AC168DF825D814D
```

> **Note:** `build/` is ignored by Git. Upload `build/app/outputs/flutter-apk/app-release.apk` under **GitHub → Releases → Create a new release** with tag `v1.0.0` so the download link above serves the APK directly.

</details>

---

## Tech Stack

| Category | Technology |
| :--- | :--- |
| **Framework** | Flutter · Dart `^3.10.1` |
| **Backend** | Firebase Auth · Cloud Firestore |
| **Push Notifications** | Firebase Cloud Messaging (`firebase_messaging: ^15.0.0`) · `flutter_local_notifications: ^18.0.1` |
| **State Management** | `provider: ^6.1.5+1` |
| **HTTP / Networking** | `http: ^1.6.0` |
| **Google Sign-In** | `google_sign_in` |
| **PDF Export** | `pdf: ^3.10.7` · `printing: ^5.12.0` |
| **Image Picker** | `image_picker: ^1.2.1` |
| **Permissions** | `permission_handler: ^11.3.0` |
| **Formatting** | `intl: ^0.19.0` |
| **External Links** | `url_launcher: ^6.2.1` |
| **Local Storage** | `shared_preferences: ^2.2.2` |
| **Icons** | `cupertino_icons: ^1.0.8` |
| **Dev Tools** | `flutter_lints: ^6.0.0` · `flutter_launcher_icons: ^0.13.1` · `flutter_test` |

---

## Getting Started

### Prerequisites
- **Flutter SDK** compatible with Dart `^3.10.1` — verify with `flutter --version`
- **Android Studio** (with Java 17) or **VS Code** with the Flutter & Dart plugins
- **Connected Android device** or emulator/simulator

### Setup & Run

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

# Optional: split APKs (smaller per-ABI size)
flutter build apk --split-per-abi

# Optional: Android App Bundle (for Google Play)
flutter build appbundle --release
```

---

## Firebase Services

| Service | Purpose |
| :--- | :--- |
| **Firebase Auth** | Email/Password login, Google Sign-In, persistent auth state |
| **Cloud Firestore** | User profiles, community feedback & app data |
| **Firebase Cloud Messaging (FCM)** | Remote push notifications & background message handler |

- **Firebase Project ID:** `currensee-636ed`
- **Configured platforms:** Android, iOS, Web, Windows *(Linux not configured in `firebase.json`)*
- **Reconfigure with your own Firebase project:**

```bash
flutterfire configure
```

---

## Live Rate API & Notifications

### Exchange Rate API
Free, open-source API — no API key required:

```text
https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/pkr.json
```

### Notification Layer

| Type | Usage |
| :--- | :--- |
| **FCM** | Remote push notifications via `_firebaseMessagingBackgroundHandler` |
| **Local alerts** | `RateCheckService` checks **USD, EUR, GBP, SAR, AED, CNY** vs **PKR** every **15 minutes** |

- **Android channel ID:** `high_importance_channel` (`High Importance Notifications`)
- **Snapshot storage:** previous rates saved under `previous_rates` in `shared_preferences`
- **Permission:** `android.permission.POST_NOTIFICATIONS`

---

## Design System

<img src="screenshots/palette.jpg" alt="CurrenSee brand palette — primary gold, gold dark, gold light, light background, dark background and dark card" width="100%" />

Defined in [`lib/Constants/Constants.dart`](lib/Constants/Constants.dart):

| Token | Hex | Role |
| :--- | :--- | :--- |
| `gold` | `#C7A729` | Primary Gold |
| `goldDark` | `#B8941F` | Gold Dark |
| `goldLight` | `#D4B84A` | Gold Light |
| `lightBg` | `#F5F0E8` | Light Background |
| `darkBg` | `#0D0D0D` | Dark Background |
| `darkCard` | `#1E1E1E` | Dark Card |

---

## Project Structure

<details>
<summary><b>View full folder structure</b></summary>

<br />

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
├── screenshots/
│   ├── raw/                                  # Original device captures (01–14)
│   ├── banner.jpg                            # README hero banner
│   ├── core_experience.jpg                   # Onboarding, login & home dashboard
│   ├── currency_tools.jpg                    # Converter, currency list & rate info
│   ├── alerts_insights.jpg                   # PDF report, rate alerts & notifications
│   ├── news_community.jpg                    # News, reviews & help center
│   ├── themes.jpg                            # Profile — light vs dark mode
│   └── palette.jpg                           # Brand palette card
├── scripts/
│   └── generate_readme_assets.py             # Regenerates all README showcase visuals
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

</details>

---

## App Screens Summary

<details>
<summary><b>View all screens &amp; modules</b></summary>

<br />

| Screen | Category | Description |
| :--- | :--- | :--- |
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

</details>

---

## Android Build Notes

<details>
<summary><b>View build configuration &amp; known notes</b></summary>

<br />

- **`android/app/build.gradle.kts`**: `applicationId: com.example.curren_see`, Java/Kotlin `17`, `coreLibraryDesugaring` (`desugar_jdk_libs:2.1.4`), `multiDexEnabled = true`, release signing currently set to `debug`.
- **`android/build.gradle.kts`**: Enforces minimum `compileSdk 34` for Android subprojects (fixes `android:attr/lStar not found` in plugins like `printing`).
- **`android/gradle.properties`**: `android.useAndroidX=true`, `android.builtInKotlin=false`, `android.newDsl=false`.
- **Launcher Icon Asset Note**: `pubspec.yaml` references `assets/logo.png` under `flutter_launcher_icons`, while `assets/` currently contains `logo.jpeg`.
- **Tests Note**: `test/widget_test.dart` currently contains the default Flutter counter smoke test.
- **Firebase Functions Note**: `firebase.json` declares a `functions` block pointing to `functions/`, which is not included in this repository.

</details>

---

## Developer

<p align="center">
  <b>Abdul Wasay Ali</b><br />
  <a href="https://github.com/AbdulWasayAli">
    <img src="https://img.shields.io/badge/GitHub-@AbdulWasayAli-17171A?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub — @AbdulWasayAli" />
  </a>
</p>

<p align="center">
  <sub>Built with Flutter &amp; Firebase · If you like CurrenSee, consider giving the repository a ⭐</sub>
</p>
