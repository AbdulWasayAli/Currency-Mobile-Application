# CurrenSee: Currency Converter & Rate Alerts

A cross-platform currency companion mobile app built with **Flutter** and **Firebase**. It brings real-time exchange rates, instant currency conversion, 30-day trend charts, automated 15-minute rate alerts, currency market news, PDF reports and a complete user account system together — wrapped in a clean, gold-themed UI with light & dark mode support.

- **Version:** `1.0.0+1` (Android, iOS, Web, Windows)
- **APK Download:** Available on the [Releases page](https://github.com/AbdulWasayAli/Currency-Mobile-Application/releases/latest) (`app-release.apk`, 56.2 MB)
- **Repository:** [AbdulWasayAli/Currency-Mobile-Application](https://github.com/AbdulWasayAli/Currency-Mobile-Application)

---

## Screenshots

<p align="center">
  <img src="screenshots/core_experience.jpg" width="100%" alt="Onboarding, Login and Home Dashboard" />
</p>

<p align="center">
  <img src="screenshots/currency_tools.jpg" width="100%" alt="Currency Converter, Currency List and Exchange Rate Info" />
</p>

<p align="center">
  <img src="screenshots/alerts_insights.jpg" width="100%" alt="PDF Report, Rate Alerts and Notifications" />
</p>

<p align="center">
  <img src="screenshots/news_community.jpg" width="100%" alt="News &amp; Trends, Reviews and Help &amp; Support" />
</p>

<p align="center">
  <img src="screenshots/themes.jpg" width="100%" alt="Profile in Light and Dark Mode" />
</p>

---

## Key Features

### Currency Experience
- **Currency Converter:** Convert between currencies in real time using live exchange rates.
- **Currency List:** Browse 339+ supported currencies at a glance with flags and codes.
- **Exchange Rate Information:** View live exchange rates with up-to-date values and 30-day trend charts.
- **Conversion History:** Review, track and delete past currency conversions synced to Cloud Firestore.
- **PDF Export:** Export and print exchange-rate reports using `pdf` and `printing`.
- **Live Rate API:** Free, open-source [Currency API](https://github.com/fawazahmed0/exchange-api) served via jsDelivr — no API key required.

### Rate Alerts & Market Insights
- **Automated Rate Checks:** `RateCheckService` runs on startup and every **15 minutes**.
- **Tracked Currencies:** Monitors **USD, EUR, GBP, SAR, AED, CNY** against **PKR**.
- **Dual Notification Layer:** Remote **Firebase Cloud Messaging (FCM)** plus local alerts via `flutter_local_notifications`.
- **User Controls:** Toggle alerts via `master_switch_on`, `rate_alerts_on` and `app_updates_on` preferences in `shared_preferences`.
- **Rate Alert Cards:** Create custom above/below target-rate alerts with live-rate lookup and enable/disable toggles.
- **News & Market Trends:** Dedicated news feed with categories (Forex, Crypto, Economy), search, major-pair trend cards and full article detail views.
- **External Links:** Open full news sources directly via `url_launcher`.

### Account, Personalization & Support
- **Auth & Onboarding:** First-launch onboarding slides, Email/Password auth, Google Sign-In via Firebase Auth and persistent auto-login.
- **Password Rules:** Minimum 8 characters with uppercase, lowercase, number and special character required on sign-up.
- **Profile Management:** View and edit display name, email and profile photo (`image_picker` + Cloudinary), plus a dedicated Change Password screen.
- **Community & Support:** Submit app feedback and ratings, browse community reviews, and contact support through the Help Center.
- **Dark / Light Mode:** Smooth theme switching persisted via `Provider` + `ThemeProvider`.
- **Brand Palette:** Gold-themed UI (`#C7A729`) defined in `lib/Constants/Constants.dart`.

---

## Tech Stack & Versions

| Layer | Technology | Version |
| :--- | :--- | :--- |
| **Framework** | Flutter (Dart SDK) | `^3.10.1` |
| **App Version** | `curren_see` | `1.0.0+1` |
| **Auth** | `firebase_auth` / `google_sign_in` | `5.2.0` / `6.3.0` |
| **Database** | `cloud_firestore` / `firebase_core` | `5.4.0` / `3.4.0` |
| **Notifications** | `firebase_messaging` / `flutter_local_notifications` | `^15.0.0` / `^18.0.1` |
| **State Management** | `provider` | `^6.1.5+1` |
| **Networking** | `http` | `^1.6.0` |
| **Exchange Rates** | `@fawazahmed0/currency-api` via jsDelivr | `latest` |
| **Market News** | NewsData.io API | — |
| **PDF Reports** | `pdf` / `printing` | `^3.10.7` / `^5.12.0` |
| **Media & Storage** | `image_picker` / Cloudinary uploads | `^1.2.1` / — |
| **Local Storage** | `shared_preferences` | `^2.2.2` |
| **Utilities** | `intl` / `url_launcher` / `permission_handler` | `^0.19.0` / `^6.2.1` / `^11.3.0` |
| **Dev Tools** | `flutter_lints` / `flutter_launcher_icons` | `^6.0.0` / `^0.13.1` |

---

## Folder Structure

The `lib/` directory follows a screen-based Flutter layout:

```text
curren_see/
├── android/                                  # Native Android build configs, Gradle fixes & manifests
├── assets/
│   └── logo.jpeg                             # App logo asset
├── ios/ linux/ web/ windows/                 # Multi-platform Flutter targets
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
├── lib/
│   ├── main.dart                             # App entry — Firebase init, FCM, local notifications & RateCheckService
│   ├── firebase_options.dart                 # FlutterFire multi-platform configuration (currensee-636ed)
│   ├── Constants/
│   │   └── Constants.dart                    # Brand gold, light mode & dark mode color constants
│   ├── Module/
│   │   ├── currency_model.dart               # Currency data model
│   │   └── NewsArticleModel.dart             # News article data model
│   ├── theme/
│   │   ├── App_Theme.dart                    # Light & dark ThemeData definitions
│   │   └── Theme_Provider.dart               # ChangeNotifier for theme switching & persistence
│   └── Screens/
│       ├── on_screen.dart                    # First-launch onboarding slides
│       ├── Login_Screen.dart                 # Email/Password & Google Sign-In
│       ├── Register_Screen.dart              # Account registration with validation
│       ├── Home_Screen.dart                  # Main scaffold (drawer + bottom navigation)
│       ├── HomeTab_Screen.dart               # Home dashboard tab content
│       ├── CurrencyConverter_Screen.dart     # Real-time currency converter
│       ├── Currency_ListScreen.dart          # All supported currencies list
│       ├── ExchangeRate_InformationScreen.dart # Live rates & 30-day trend charts
│       ├── CurrencyHistory_Screen.dart       # Conversion history tracker
│       ├── RateAlerts_Screen.dart            # Rate alert configuration & status
│       ├── CurrencyNews_MarketTrends_Screen.dart # Currency news & market trends feed
│       ├── NewsDetail_Screen.dart            # Full news article viewer
│       ├── AppNotifications_Screen.dart      # Notification preferences & test notification
│       ├── UserPreferences_Screen.dart       # App & alert toggle preferences
│       ├── UserSupport_HelpCenter_Screen.dart # Support & help center
│       ├── FeedBack_Screen.dart              # Submit feedback (Firestore)
│       ├── AllFeedbacks_Screen.dart          # Community feedback & reviews
│       ├── Profile_Screen.dart               # User profile view
│       ├── EditProfile_Screen.dart           # Edit display name, email & profile photo
│       └── Changepassword_Screen.dart        # Change account password
├── test/
│   └── widget_test.dart                      # Default Flutter counter smoke test
├── firebase.json                             # FlutterFire platform & project mapping
├── .firebaserc                               # Default Firebase project alias
├── pubspec.yaml                              # Version (1.0.0+1), dependencies & assets
└── README.md
```

---

## Firestore Collections

- **`users/{uid}`** — `name`, `contactNumber`, `email`, `profileImage`, `uid`, `fcmToken`
  - **`conversionHistory/{docId}`** — `fromCurrency`, `toCurrency`, `amount`, `result`, `rate`, `timestamp`
  - **`rateAlerts/{docId}`** — `fromCurrency`, `toCurrency`, `targetRate`, `condition` (`above` / `below`), `isActive`, `createdAt`
  - **`settings/notifications`** — `masterSwitch`, `rateAlerts`, `appUpdates`, `updatedAt`
- **`feedbacks/{docId}`** — `uid`, `name`, `rating`, `message`, `createdAt`
- **`support_messages/{docId}`** — `name`, `email`, `subject`, `message`, `timestamp`

---

## Getting Started

### 1. Clone and install dependencies
```bash
git clone https://github.com/AbdulWasayAli/Currency-Mobile-Application.git
cd Currency-Mobile-Application
flutter pub get
```

### 2. Firebase configuration
- Place `google-services.json` inside `android/app/` (and `GoogleService-Info.plist` inside `ios/Runner/` for iOS).
- Platform options live in `lib/firebase_options.dart` (Firebase project ID `currensee-636ed`).
- To connect your own Firebase project, run:
```bash
flutterfire configure
```

### 3. Optional API configuration
The exchange-rate API works out of the box with no key. For live market news and profile photo uploads, check these values in the source:
- **NewsData.io:** set your API key in `lib/Screens/CurrencyNews_MarketTrends_Screen.dart` (`_newsApiKey`).
- **Cloudinary:** set your cloud name and unsigned upload preset in `lib/Screens/EditProfile_Screen.dart` (`cloudName`, `uploadPreset`).

### 4. Run or build the app
```bash
# Run in debug mode
flutter run

# Static analysis
flutter analyze

# Build Android Release APK
flutter build apk --release
# Output: build/app/outputs/flutter-apk/app-release.apk
```

Build notes:
- The Android build uses Java/Kotlin 17, `coreLibraryDesugaring` (`desugar_jdk_libs:2.1.4`) and MultiDex; `android/build.gradle.kts` enforces `compileSdk 34` for subprojects.
- Release signing currently uses the `debug` signing config — configure a release keystore before Play Store distribution.
- `firebase.json` declares a `functions` block pointing to `functions/`, which is not included in this repository.

---

## Demo Accounts

CurrenSee uses live Firebase Authentication — no demo accounts are bundled. Launch the app, tap **Register**, and create an account with a valid email and password (8+ characters with uppercase, lowercase, number and special character).

---

## Team

Built with **Flutter** and **Firebase** by [@AbdulWasayAli](https://github.com/AbdulWasayAli).
