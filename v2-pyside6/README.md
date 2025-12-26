<div align="center">

# Spring Change Detection — Desktop Application (v2)

**Standalone PySide6 Windows Desktop App for Automotive Suspension Spring Change Detection & Fleet Mass Analytics (PTA Excel · VP & VU)**

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![PySide6](https://img.shields.io/badge/PySide6-Qt_Desktop-41CD52?style=for-the-badge&logo=qt&logoColor=white)](https://doc.qt.io/qtforpython-6/)
[![Pandas](https://img.shields.io/badge/Pandas-Data_Engine-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Charts-11557C?style=for-the-badge&logo=python&logoColor=white)](https://matplotlib.org/)
[![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](../LICENSE)

</div>

---

## Live Demo

<div align="center">
  <img src="assets/demo.gif" alt="Spring Change Detection v2 PySide6 Desktop Demo" width="760" />
</div>

---

## Problem Statement

Automotive chassis engineering teams routinely compare successive **PTA (Plan Technique d'Application)** Excel workbooks across **VP (Passenger Vehicles)** and **VU (Utility Vehicles)** configurations to audit suspension spring reference changes and suspended mass shifts.

While **[v1 (`v1-streamlit/`)](../v1-streamlit/)** proved the workflow in a browser, teams needed a **local, zero-setup Windows desktop executable** that runs completely offline without managing Python virtual environments or browser sessions. **v2 (PySide6)** rebuilds the entire pipeline as a fast, native Qt desktop application packaged via PyInstaller.

---

## System Architecture

```mermaid
flowchart LR
    A["Old & New PTA Excel (.xlsx/.xls)"] --> B["Guide & File Loader"]
    B --> C["Data Cleaning & Normalization"]
    C --> D["VP / VU Composite-Key Diff Engine"]
    D --> E["Unique Motors & Fleet KPIs"]
    D --> F["Native Matplotlib Visualizations"]
    D --> G["Multi-Tab Results & Excel Export"]
```

---

## Key Features

- **Native Offline Desktop UI (Qt / PySide6)**: Sidebar-driven 4-step workflow (*Guide → Upload → Analysis → Results*) with zero browser overhead.
- **Built-in Onboarding Guide**: Embedded walkthrough video player (`PySide6.QtMultimedia`) so engineers can learn the workflow directly inside the app.
- **Dual Vehicle Mode (`VP` & `VU`)**: Deterministic composite-key matching across passenger and utility vehicle PTA Excel workbooks.
- **Automated Change Detection & Unique Motors Analysis**: Classifies every vehicle configuration as *New*, *Spring Changed*, or *Unchanged* alongside fleet mass deltas and motor breakdowns.
- **Interactive Charts & Multi-Tab Results**: Native Matplotlib mass status visualizations and tabbed sheet inspection with color-coded change highlighting.
- **One-Click Styled Excel Export**: Exports highlighted comparison reports directly to disk using OpenPyXL.
- **Standalone Windows `.exe` Packaging**: Ships cleanly as a single-file desktop binary via PyInstaller.

---

## Tech Stack

| Layer | Technology | Role |
| :--- | :--- | :--- |
| **Desktop GUI** | PySide6 (Qt for Python) | Native dark-mode interface, sidebar navigation, embedded multimedia guide |
| **Data Engine** | Pandas, NumPy | Workbook cleaning, VP/VU composite-key diffing, fleet mass calculations |
| **Excel I/O** | OpenPyXL, xlrd | Multi-sheet `.xlsx`/`.xls` parsing and color-coded report export |
| **Visualization** | Matplotlib (`backend_qt5agg`) | Embedded mass distribution and change-status charts |
| **Packaging** | PyInstaller | Single-file windowed Windows `.exe` distribution |

---

## Application Screenshots

| 1. Built-in Guide | 2. Upload PTA Files |
| :---: | :---: |
| ![Guide](images/1_guide.png) | ![Uploads](images/2_uploads.png) |
| **3. Data Analysis & KPIs** | **4. Results & Export** |
| ![Analysis](images/3_analysis.png) | ![Results](images/4_results.png) |

---

## Quick Start

### Prerequisites

- Python `3.11+`
- `pip`

### Installation & Run

```bash
# 1. Navigate to v2-pyside6
cd v2-pyside6

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the desktop application
python main.py
```

---

## Build Standalone Windows `.exe` (PyInstaller)

```bash
pyinstaller --name="Spring Change Detection" --onefile --windowed \
  --icon=resources/icons/app_icon.ico \
  --add-data=video:video \
  --add-data=resources:resources \
  --add-data=gui:gui \
  --add-data=utils:utils \
  --add-data=data_processing.py:. \
  --hidden-import=gui --hidden-import=utils --hidden-import=PySide6 \
  --hidden-import=pandas --hidden-import=openpyxl --hidden-import=xlrd \
  --hidden-import=matplotlib.backends.backend_qt5agg \
  --hidden-import=PySide6.QtMultimedia \
  --add-data="venv\Lib\site-packages\PySide6\plugins:PySide6/plugins" \
  main.py
```

---

## Workflow

1. **Guide** — Watch the built-in onboarding walkthrough video if using the tool for the first time.
2. **Upload Files** — Select `VP` or `VU`, then load the old and new PTA Excel workbooks.
3. **Analysis** — Review KPI cards (total vehicles, new cars, spring changes, net fleet mass delta) and distribution charts.
4. **Results** — Inspect color-coded tabs (`Analysis Results`, `Entete`, `Options`) and export the highlighted Excel report.

---

## Project Structure

```text
v2-pyside6/
├── assets/
│   └── demo.gif               # Animated desktop workflow preview
├── gui/                       # PySide6 windows, sidebar, tabs & views
├── images/                    # Application screenshots
├── resources/                 # Icons and static UI assets
├── utils/                     # Helper utilities
├── video/                     # Embedded onboarding walkthrough video
├── data_processing.py         # Core PTA diff & mass analytics engine
├── main.py                    # Desktop application entry point
├── requirements.txt
└── README.md
```

---

## Troubleshooting

**`ModuleNotFoundError: No module named 'PySide6'`**

Install PySide6 inside your active virtual environment:

```bash
pip install PySide6
```

If using a virtual environment, verify it is activated before running `python main.py` or PyInstaller.

---

## Author

**Skikri Hassane** — AI & Data Science Engineer

[![GitHub](https://img.shields.io/badge/GitHub-SkikriHassane01-181717?style=flat-square&logo=github)](https://github.com/SkikriHassane01)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Hassane_Skikri-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/hassane-skikri/)
