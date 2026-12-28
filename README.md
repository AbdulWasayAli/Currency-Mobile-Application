# CurrenSee

**CurrenSee** is a Flutter-based currency companion app that provides real-time exchange rates, currency conversion, rate alerts, market news, PDF export, and a full user account system — all wrapped in a clean gold-themed UI with light & dark mode support.

> 4th Semester E-Project

---

## Project & Release Info

| Field | Value |
|---|---|
| **App Name** | CurrenSee |
| **Package Name (`pubspec.yaml`)** | `curren_see` |
| **Android Application ID** | `com.example.curren_see` |
| **Current Version** | `1.0.0+1` (`versionName`: `1.0.0`, `versionCode`: `1`) |
| **Dart SDK** | `^3.10.1` |
| **Repository** | `https://github.com/AbdulWasayAli/Currency-Mobile-Application` |
| **Firebase Project ID** | `currensee-636ed` |
| **Initial Final Commit** | April 5, 2026 (`0a73c89` — `final mobile application`) |
| **README Docs Commit** | May 25, 2026 (`4eb24f6` — `docs: add full project README`) |
| **APK / GitHub Release** | No `.apk` file or GitHub Release tag is currently published in this repo |

### Supported Platforms

| Platform | Folder | Firebase Configured |
|---|---|---|
| Android | `android/` | Yes (`google-services.json` + `firebase_options.dart`) |
| iOS | `ios/` | Yes (`firebase_options.dart`) |
| Web | `web/` | Yes (`firebase_options.dart`) |
| Windows | `windows/` | Yes (`firebase_options.dart`) |
| Linux | `linux/` | Not configured in `firebase.json` |

---

## APK Build & Release

> **Note:** There is currently no pre-built `.apk` stored in this repository and no published GitHub Release tag yet. You can build the APK locally using the commands below and upload it under **GitHub → Releases → Create a new release** (for example, tag `v1.0.0`).

### Build Release APK
```bash
flutter build apk --release
```
Output location:
```
build/app/outputs/flutter-apk/app-release.apk
```

### Build Split APKs (smaller per-ABI size)
```bash
flutter build apk --split-per-abi
```

### Build Android App Bundle (for Google Play)
```bash
flutter build appbundle --release
```

### Android Build Configuration (`android/app/build.gradle.kts`)
- **Java / Kotlin Target:** `17`
- **Core Library Desugaring:** Enabled (`com.android.tools:desugar_jdk_libs:2.1.4`)
- **MultiDex:** Enabled (`multiDexEnabled = true`)
- **Signing Config (release):** Currently uses the `debug` signing config — replace with a proper release keystore before Play Store distribution.
- **Permissions (`AndroidManifest.xml`):** `android.permission.POST_NOTIFICATIONS`

---

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | Flutter (Dart `^3.10.1`) |
| Authentication | Firebase Auth — Email/Password & Google Sign-In |
| Database | Cloud Firestore |
| Notifications | Firebase Cloud Messaging (FCM) + `flutter_local_notifications` |
| State Management | Provider |
| HTTP Client | `http` |
| Local Storage | `shared_preferences` |
| Media | `image_picker` |
| PDF Export | `pdf` + `printing` |
| Formatting | `intl` |
| External Links | `url_launcher` |

---

## Features

### Authentication
- Email/Password Sign Up & Sign In
- Google Sign-In
- Onboarding screen (`OnScreen`) shown only on first launch (`seen_onboarding` flag in `shared_preferences`)
- Auth state persistence via `FirebaseAuth.instance.authStateChanges()` (`AuthWrapper`)

### Currency Tools
- **Currency Converter** — Convert between currencies in real time
- **Currency List** — Browse supported currencies
- **Exchange Rate Information** — View live exchange rates at a glance
- **Conversion History** — Track past conversions

### Rate Alerts
- Automated background rate check every **15 minutes** (`RateCheckService` in `lib/main.dart`)
- Tracks **USD, EUR, GBP, SAR, AED, CNY** against **PKR**
- Triggers local push notifications when rates change
- Controlled via `master_switch_on` and `rate_alerts_on` preferences in `shared_preferences`

### News & Trends
- Currency News & Market Trends screen
- News Detail view with full article content
- External article links via `url_launcher`

### User Account
- Profile screen with editable display name and profile photo (`image_picker`)
- Edit Profile and Change Password screens
- Firestore-backed user data

### Community
- Feedback submission (stored in Cloud Firestore)
- All Feedbacks / Reviews screen

### Settings & More
- **Dark / Light Mode** toggle (persisted via `Provider` + `ThemeProvider`)
- User Preferences screen
- App Notifications management screen
- User Support & Help Center
- PDF export support (`pdf` + `printing`)

---

## Project Structure

```
d:\curren_see\
├── android/                                  # Android native project & Gradle config
├── assets/                                   # App assets (currently contains logo.jpeg)
├── ios/                                      # iOS native project
├── linux/                                    # Linux desktop scaffold
├── web/                                      # Web scaffold
├── windows/                                  # Windows desktop scaffold
├── test/
│   └── widget_test.dart                      # Default Flutter smoke test
├── lib/
│   ├── main.dart                             # App entry, Firebase init, FCM setup, RateCheckService
│   ├── firebase_options.dart                 # FlutterFire generated config
│   ├── Constants/
│   │   └── Constants.dart                    # Brand, light, and dark mode color constants
│   ├── theme/
│   │   ├── App_Theme.dart                    # Light and dark ThemeData
│   │   └── Theme_Provider.dart               # ChangeNotifier for theme switching
│   ├── Module/
│   │   ├── currency_model.dart
│   │   └── NewsArticleModel.dart
│   └── Screens/
│       ├── on_screen.dart                    # Onboarding
│       ├── Login_Screen.dart                 # Sign In
│       ├── Register_Screen.dart              # Sign Up
│       ├── Home_Screen.dart                  # Main scaffold (drawer + bottom nav)
│       ├── HomeTab_Screen.dart               # Home tab content
│       ├── CurrencyConverter_Screen.dart
│       ├── Currency_ListScreen.dart
│       ├── ExchangeRate_InformationScreen.dart
│       ├── CurrencyHistory_Screen.dart
│       ├── RateAlerts_Screen.dart
│       ├── CurrencyNews_MarketTrends_Screen.dart
│       ├── NewsDetail_Screen.dart
│       ├── AppNotifications_Screen.dart
│       ├── UserPreferences_Screen.dart
│       ├── UserSupport_HelpCenter_Screen.dart
│       ├── FeedBack_Screen.dart
│       ├── AllFeedbacks_Screen.dart
│       ├── Profile_Screen.dart
│       ├── EditProfile_Screen.dart
│       └── Changepassword_Screen.dart
├── firebase.json                             # FlutterFire & Firebase config
├── .firebaserc                               # Default Firebase project alias
└── pubspec.yaml                              # App metadata, version, and dependencies
```

---

## Dependencies (`pubspec.yaml`)

### Runtime Dependencies

| Package | Version Constraint |
|---|---|
| `cupertino_icons` | `^1.0.8` |
| `firebase_core` | (unpinned) |
| `firebase_auth` | (unpinned) |
| `cloud_firestore` | (unpinned) |
| `provider` | `^6.1.5+1` |
| `http` | `^1.6.0` |
| `pdf` | `^3.10.7` |
| `printing` | `^5.12.0` |
| `intl` | `^0.19.0` |
| `shared_preferences` | `^2.2.2` |
| `url_launcher` | `^6.2.1` |
| `google_sign_in` | (unpinned) |
| `image_picker` | `^1.2.1` |
| `firebase_messaging` | `^15.0.0` |
| `permission_handler` | `^11.3.0` |
| `flutter_local_notifications` | `^18.0.1` |

### Dev Dependencies

| Package | Version Constraint |
|---|---|
| `flutter_test` | SDK |
| `flutter_lints` | `^6.0.0` |
| `flutter_launcher_icons` | `^0.13.1` |

---

## Installation

### 1) Prerequisites
- **Flutter SDK** compatible with Dart `^3.10.1`
- **Android Studio** (with Java 17) for Android builds, or **Xcode** for iOS builds
- A **Firebase project** configured for the app

### 2) Install packages
From the project root:

```bash
flutter pub get
```

---

## Firebase Setup

### 1) Enable Firebase Services
- **Firebase Authentication**
  - Email/Password
  - Google Sign-In
- **Cloud Firestore**
- **Firebase Cloud Messaging (FCM)**

### 2) FlutterFire Configuration
This repository includes `lib/firebase_options.dart` and `firebase.json` targeting Firebase project `currensee-636ed`.

To re-generate configuration for your own Firebase project:

```bash
flutterfire configure
```

> **Note:** `firebase.json` also declares a `functions` codebase pointing to `functions/`, which is not included in this repository.

---

## Running the App

```bash
flutter run
```

---

## Currency API

Live exchange rates are fetched from a free, open-source API (no API key required):

```
https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/pkr.json
```

---

## Notifications (FCM + Local Alerts)

| Type | Usage |
|---|---|
| **FCM (Firebase Cloud Messaging)** | Remote push notifications (background handler in `lib/main.dart`) |
| **`flutter_local_notifications`** | Local rate-change alerts triggered on startup and every **15 minutes** |

- Android notification channel ID: `high_importance_channel` (`High Importance Notifications`)
- Previous rate snapshots are persisted in `shared_preferences` under `previous_rates`
- Controlled by `master_switch_on` and `rate_alerts_on` in `shared_preferences`

---

## Authentication Rules

### Sign Up — Password Requirements
Password must contain:
- At least **8 characters**
- At least one **uppercase letter** (A–Z)
- At least one **lowercase letter** (a–z)
- At least one **number** (0–9)
- At least one **special character** (`!@#$%^&*` etc.)

### Sign In — Error Messaging
User-friendly messages are shown for common failures:
- Invalid email format
- Wrong email or password
- Disabled account
- Too many attempts
- No internet connection
- Google Sign-In cancelled

---

## App Theme

Brand color palette defined in `lib/Constants/Constants.dart`:

| Token | Hex |
|---|---|
| Primary Gold (`gold`) | `#C7A729` |
| Gold Dark (`goldDark`) | `#B8941F` |
| Gold Light (`goldLight`) | `#D4B84A` |
| Light Background (`lightBg`) | `#F5F0E8` |
| Dark Background (`darkBg`) | `#0D0D0D` |
| Dark Card (`darkCard`) | `#1E1E1E` |

- Themes: `lib/theme/App_Theme.dart`
- Theme state management: `lib/theme/Theme_Provider.dart`

---

## Running Tests

```bash
flutter test
```

> **Note:** `test/widget_test.dart` currently still contains the default Flutter counter smoke test and has not yet been updated for CurrenSee widgets.

---

## Test Credentials

> Warning: Remove or replace test credentials before sharing sensitive access publicly.

| Account | Email | Password | Auth Method |
|---|---|---|---|
| Test User 1 | `user1@gmail.com` | `Us@12345678` | Email/Password |
| Google Account | Any Gmail | Any Gmail | Google Sign-In |

---

## Notes / Troubleshooting

- **Launcher Icon Asset Mismatch:** `pubspec.yaml` configures `flutter_launcher_icons` with `image_path: "assets/logo.png"`, while the `assets/` directory currently contains `logo.jpeg`. Rename or convert the file (or update `pubspec.yaml`) before re-running `dart run flutter_launcher_icons`.
- **Firebase Issues:** Ensure `android/app/google-services.json` (and iOS `GoogleService-Info.plist` if building for iOS) matches your Firebase project, and confirm Auth providers are enabled in Firebase Console.
- **Notifications Not Appearing:** Confirm the `POST_NOTIFICATIONS` permission is granted on Android 13+ and FCM is properly configured.
- **Release Signing:** Update `signingConfig` in `android/app/build.gradle.kts` from `debug` to a release keystore before publishing to production.
