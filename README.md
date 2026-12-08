<div align="center">

<img src="frontend/assets/icons/app_icon.png" alt="FinMate Logo" width="110" />

# FinMate

**Your AI-Powered Personal Finance & Investing Companion**

Built with **Flutter**, **FastAPI**, and **Google Gemini** - *Created in 2nd Year*

[![made-with-flutter](https://img.shields.io/badge/Made%20with-Flutter-1f425f.svg)](https://flutter.dev/)
[![made-with-dart](https://img.shields.io/badge/Made%20with-Dart-1f425f.svg)](https://dart.dev/)
[![made-with-python](https://img.shields.io/badge/Made%20with-Python-1f425f.svg)](https://www.python.org/)
[![made-with-fastapi](https://img.shields.io/badge/Made%20with-FastAPI-1f425f.svg)](https://fastapi.tiangolo.com/)
[![Google Gemini](https://img.shields.io/badge/Powered%20by-Google%20Gemini-8E75B2.svg)](https://aistudio.google.com/)
[![MIT license](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Open Source Love svg1](https://badges.frapsoft.com/os/v1/open-source.svg?v=103)](https://github.com/ellerbrock/open-source-badges/)

[About](#-about-the-project) •
[Screenshots](#screenshots) •
[Features](#-features) •
[Architecture](#-architecture) •
[Quick Start](#-quick-start) •
[API](#-local-urls--api-endpoints) •
[Docs](#-additional-documentation)

</div>

---

## 💡 About the Project

**FinMate** is a full-stack personal finance and investing assistant **built during my 2nd year** (originally developed as an ideathon project) with the goal of making money management intuitive, automated, and accessible, especially for students and young earners.

Managing expenses across multiple apps, manually logging every transaction, and figuring out where money actually goes can be overwhelming. FinMate brings everything together in one place:

- **Unified Money Hub:** Track daily expenses, manage category budgets, monitor savings goals, and keep an eye on your investment portfolio from a single dashboard.
- **Smart Automation:** On Android, FinMate can parse bank SMS alerts to auto-import transactions, reducing manual entry.
- **AI-First Guidance:** Powered by **Google Gemini** via a FastAPI backend, FinMate provides conversational financial Q&A, spending summaries, and daily AI-generated financial tips.
- **Cross-Platform & Privacy-Aware:** Runs on Android, Web, and Windows Desktop with local SQLite storage and biometric/local authentication support.

---

## Screenshots

<p align="center">
  <img src="docs/screenshots/dashboard.webp" alt="Dashboard" width="18%" />
  <img src="docs/screenshots/spending-overview.webp" alt="Spending Overview" width="18%" />
  <img src="docs/screenshots/ai-insights.webp" alt="AI Financial Insights" width="18%" />
  <img src="docs/screenshots/ai-chat.webp" alt="AI Chat" width="18%" />
  <img src="docs/screenshots/investments.webp" alt="Investment Portfolio" width="18%" />
</p>

| Screen | Description |
| :--- | :--- |
| **Dashboard** | Balance, expenses, quick actions, and spending summary |
| **Spending Overview** | Category-wise spending breakdown and progress bars |
| **AI Insights** | AI-generated financial alerts and savings tips |
| **AI Chat** | Conversational finance assistant with Excel/CSV export |
| **Investments** | Portfolio value, holdings, and profit/loss tracking |

---

## ✨ Features

### 📊 Dashboard & Analytics
- **Visual Overview:** Real-time financial metrics, spending trends, and category breakdowns powered by `fl_chart` and `syncfusion_flutter_charts`.
- **Spending Summaries:** Generate structured summaries of your expenses via the backend `/view-summary` endpoint.
- **Modern Material 3 UI:** Clean card-based layouts with smooth animations, responsive navigation (desktop sidebar + mobile bottom bar), and Light/Dark theme support.

### 💸 Expense Tracking & Smart Import
- **Multi-Category Logging:** Track and filter expenses by date, category, and amount.
- **SMS Auto-Import (Android):** Automatically detects and extracts expense details from bank transaction SMS messages.
- **Receipt Capture:** Camera and image picker integration for attaching receipts.
- **Excel & CSV Exports:** Export transaction reports directly to `.xlsx` and `.csv` formats.

### 📈 Budgets, Goals & Investments
- **Budget Tracking:** Set monthly spending limits per category and monitor utilization.
- **Financial Goals:** Create savings targets and track progress over time.
- **Investment Portfolio:** Track holdings, asset allocation, and profit/loss performance.

### 🤖 AI Finance Assistant
- **Gemini-Powered Chat:** Ask questions about your spending, get budgeting advice, or explore financial concepts through `/chat`.
- **Daily AI Tips:** Receive scheduled daily financial tip notifications generated via `/daily-tip`.

---

## 🏗️ Architecture

```mermaid
flowchart LR
    A["Flutter Frontend<br/>(Android / Web / Windows)"] -->|REST API| B["FastAPI Backend<br/>(Python + Uvicorn)"]
    A -->|Local Persistence| C["SQLite & SharedPreferences"]
    B -->|Prompts & Insights| D["Google Gemini API"]
    B -->|Reports| E["Excel / CSV Export<br/>(Pandas + OpenPyXL)"]
```

---

## 🛠️ Tech Stack

| Layer | Technologies |
| --- | --- |
| **Frontend** | Flutter, Dart (`^3.8.1`), Provider, `fl_chart`, `syncfusion_flutter_charts`, `sqflite`, `local_auth`, `flutter_local_notifications` |
| **Backend** | Python 3.8+, FastAPI, Uvicorn, `google-generativeai`, Pandas, OpenPyXL, `python-dotenv` |
| **AI Engine** | Google Gemini API |

---

## 📁 Project Structure

```text
FinMate/
├── backend/                    # FastAPI server & Gemini integration
│   ├── main.py                 # API routes, AI chat, daily tips, Excel/CSV export
│   ├── config.py               # Environment & Gemini API configuration
│   ├── requirements.txt        # Python dependencies
│   ├── data/                   # Backend data files
│   └── tips/                   # Financial tips assets
├── frontend/                   # Cross-platform Flutter app
│   ├── lib/
│   │   ├── main.dart           # App entry point & theme configuration
│   │   ├── models/             # Data models
│   │   ├── providers/          # State management (AppState, ThemeNotifier, NavigationState)
│   │   ├── screens/            # Dashboard, Expenses, Analytics, Budgets, Goals, Portfolio, Auth
│   │   ├── services/           # Auth, SQLite database, notifications, SMS import
│   │   └── widgets/            # Reusable UI components
│   ├── assets/icons/           # App icons (app_icon.png)
│   ├── pubspec.yaml            # Flutter dependencies
│   └── FEATURES.md             # Detailed feature documentation
├── setup.bat                   # Windows one-time environment setup
├── start.bat                   # Launch both backend and frontend on Windows
├── start_backend.bat           # Launch FastAPI backend only (Windows)
├── start_flutter.bat           # Interactive platform launcher for Flutter (Windows)
├── start_flutter_android.bat   # Launch Android emulator & Flutter app (Windows)
├── ANDROID_SETUP.md            # Android emulator & device setup guide
├── CONTRIBUTING.md             # Contribution guidelines
├── SECURITY.md                 # Security policy
├── CHANGELOG.md                # Version history
└── LICENSE                     # MIT License
```

---

## 📋 Prerequisites

- **Python** 3.8 or higher
- **Flutter SDK** (Dart SDK `^3.8.1`)
- **Google Gemini API Key** - get one from [Google AI Studio](https://aistudio.google.com/app/apikey)

---

## ⚙️ Configuration

Create a `.env` file inside `backend/` with your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

---

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/MadhavK3/FinMate.git
cd FinMate
```

### 2. Windows (Automated Scripts)

Run the one-time setup script (creates the Python virtual environment, installs backend packages, and runs `flutter pub get`):

```powershell
.\setup.bat
```

Start both the FastAPI backend and Flutter frontend:

```powershell
.\start.bat
```

Or launch components individually on Windows:
- `.\start_backend.bat` - Starts the FastAPI backend on `http://localhost:8000`
- `.\start_flutter.bat` - Prompts to run Flutter on Windows Desktop, Android Emulator, or Chrome
- `.\start_flutter_android.bat` - Launches the Android emulator and runs the app

### 3. Manual Setup (Windows / macOS / Linux)

**Backend:**
```bash
cd backend
python -m venv venv

# Activate virtual environment:
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
python main.py
```

**Frontend:**
```bash
cd frontend
flutter pub get
flutter run -d chrome
```
*(Or run `flutter run -d web-server --web-port=3000` to serve on port `3000`, or `flutter run` for a connected mobile/desktop device.)*

---

## 🌐 Local URLs & API Endpoints

Once the backend is running:

- **Backend API:** `http://localhost:8000`
- **Interactive API Docs (Swagger UI):** `http://localhost:8000/docs`
- **Health Check:** `http://localhost:8000/health`

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Root status endpoint |
| `GET` | `/health` | Backend health check |
| `POST` | `/chat` | AI finance chat assistant powered by Gemini |
| `GET` / `POST` | `/daily-tip` | Fetch or generate a daily AI financial tip |
| `POST` | `/view-summary` | Generate a structured spending summary |
| `POST` | `/download-excel` | Generate and download an Excel expense report |
| `POST` | `/generate-excel` | Generate Excel report data |
| `GET` | `/download/excel` | Download exported Excel file |
| `GET` | `/download/csv` | Download exported CSV file |

---

## 📚 Additional Documentation

- [Detailed Feature List](frontend/FEATURES.md)
- [Android Setup Guide](ANDROID_SETUP.md)
- [Contributing Guidelines](CONTRIBUTING.md)
- [Security Policy](SECURITY.md)
- [Changelog](CHANGELOG.md)

---

## Team

- Madhav Khobare
- Om Bharambe
- Atharva Lokhande
- Sidhant Mattoo

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
