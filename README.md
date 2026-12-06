<div align="center">

<img src="frontend/assets/icons/app_icon.png" alt="FinMate Logo" width="96" />

# FinMate

**AI-Powered Personal Finance & Investing Assistant**

[![Built in 2nd Year](https://img.shields.io/badge/Built%20in-2nd%20Year-8A2BE2?style=for-the-badge)](README.md)
[![Flutter](https://img.shields.io/badge/Flutter-02569B?style=for-the-badge&logo=flutter&logoColor=white)](https://flutter.dev/)
[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)](https://ai.google.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

[About](#-about-the-project) • [Features](#-features) • [Architecture](#-architecture) • [Quick Start](#-quick-start) • [API](#-api-endpoints) • [Docs](#-additional-documentation)

</div>

---

## 📖 About the Project

**FinMate** is a cross-platform personal finance and investing assistant built during my **2nd year** (originally developed for an ideathon).

Managing everyday expenses, tracking budgets, monitoring investments, and understanding spending habits often means juggling multiple disconnected tools. FinMate brings these workflows together into a single **Flutter** application backed by a **Python FastAPI** service and **Google Gemini**—combining local-first expense tracking, Android bank SMS auto-import, interactive analytics, and conversational AI financial guidance.

### What FinMate Solves
- **Frictionless Expense Logging:** Automatically parse bank transaction SMS messages on Android or log expenses manually with receipt capture.
- **Actionable Financial Clarity:** Visualize spending patterns, category budgets, savings goals, and portfolio performance in one place.
- **Conversational AI Guidance:** Ask natural-language questions about your finances, get spending summaries, and receive daily AI-generated financial tips.
- **Portable Reports:** Export structured financial data to Excel (`.xlsx`) and CSV with one click.

---

## ✨ Features

| Category | Capabilities |
| --- | --- |
| **📊 Dashboard & Analytics** | Interactive spending charts (`fl_chart`, `syncfusion_flutter_charts`), category breakdowns, and real-time financial metrics |
| **💸 Expense Tracking** | Multi-category expense logging, search & filtering, receipt scanning, and **Android SMS auto-import** |
| **🎯 Budgets & Goals** | Category spending limits, budget tracking, and personal financial goal progress |
| **📈 Investment Portfolio** | Multi-asset tracking, allocation views, and profit/loss performance monitoring |
| **🤖 AI Finance Assistant** | Google Gemini–powered chat (`/chat`), automated spending summaries (`/view-summary`), and daily AI tips (`/daily-tip`) |
| **📤 Export & Reporting** | One-click report generation and download in **Excel (`.xlsx`)** and **CSV** formats |
| **🔐 Security & UI** | Material Design 3, Light/Dark themes, local SQLite persistence (`sqflite`), and biometric/local auth (`local_auth`) |

---

## 🏗️ Architecture

```mermaid
flowchart LR
    User(["User (Web / Windows / Android)"]) --> Flutter["Flutter Frontend (Dart / Provider)"]
    Flutter -->|"Local Storage"| SQLite[("SQLite (sqflite)")]
    Flutter -->|"Android Only"| SMS["SMS Auto-Import Service"]
    Flutter -->|"REST API (HTTP)"| FastAPI["FastAPI Backend (Python)"]
    FastAPI -->|"Prompts & Summaries"| Gemini["Google Gemini API"]
    FastAPI -->|"Report Generation"| Export["Pandas & OpenPyXL (.xlsx / .csv)"]
```

---

## 🛠️ Tech Stack

- **Frontend:** Flutter, Dart (`^3.8.1`), Provider, `fl_chart`, `syncfusion_flutter_charts`, `sqflite`, `local_auth`, `flutter_local_notifications`
- **Backend:** Python 3.8+, FastAPI, Uvicorn, `google-generativeai`, Pandas, OpenPyXL, `python-dotenv`
- **AI Engine:** Google Gemini API

---

## 📁 Project Structure

```text
FinMate/
├── backend/                  # FastAPI server & Gemini integration
│   ├── main.py               # API routes, AI chat, daily tips, Excel/CSV export
│   ├── config.py             # Environment & Gemini API configuration
│   ├── requirements.txt      # Python dependencies
│   ├── data/                 # Backend data files
│   └── tips/                 # Financial tips assets
├── frontend/                 # Cross-platform Flutter app
│   ├── lib/
│   │   ├── main.dart         # App entry point
│   │   ├── models/           # Data models
│   │   ├── providers/        # State management
│   │   ├── screens/          # Dashboard, Expenses, Budgets, Goals, Portfolio, Auth, etc.
│   │   ├── services/         # Auth, SQLite database, notifications, SMS import
│   │   └── widgets/          # Reusable UI components
│   ├── assets/icons/         # App icon assets
│   ├── pubspec.yaml          # Flutter dependencies
│   └── FEATURES.md           # Detailed feature documentation
├── setup.bat                 # Windows one-time environment setup
├── start.bat                 # Launch both backend and frontend on Windows
├── start_backend.bat         # Launch FastAPI backend only (Windows)
├── start_flutter.bat         # Interactive platform launcher for Flutter (Windows)
├── start_flutter_android.bat # Launch Android emulator & Flutter app (Windows)
├── ANDROID_SETUP.md          # Android emulator & device setup guide
├── CONTRIBUTING.md           # Contribution guidelines
├── SECURITY.md               # Security policy
├── CHANGELOG.md              # Version history
└── LICENSE                   # MIT License
```

---

## 📋 Prerequisites

- **Python** 3.8 or higher
- **Flutter SDK** (Dart SDK `^3.8.1`)
- **Google Gemini API Key** — get one from [Google AI Studio](https://aistudio.google.com/app/apikey)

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

Run initial setup (creates the Python virtual environment, installs backend packages, and runs `flutter pub get`):

```powershell
.\setup.bat
```

Start both the FastAPI backend and Flutter frontend:

```powershell
.\start.bat
```

Individual launchers are also available on Windows:
- `.\start_backend.bat` — Starts the FastAPI backend on `http://localhost:8000`
- `.\start_flutter.bat` — Prompts to run Flutter on Windows Desktop, Android Emulator, or Chrome
- `.\start_flutter_android.bat` — Launches the Android emulator and runs the app

### 3. Manual Setup (Windows / macOS / Linux)

<details>
<summary><b>Click to expand manual setup instructions</b></summary>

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

</details>

---

## 🌐 API Endpoints

Once the backend is running (`http://localhost:8000`), interactive Swagger documentation is available at `http://localhost:8000/docs`.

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

## 📄 License

This project is licensed under the [MIT License](LICENSE).
