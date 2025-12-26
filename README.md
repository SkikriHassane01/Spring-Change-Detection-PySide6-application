<div align="center">

# Spring Change Detection

**Automated Automotive Suspension Spring Change Detection & Fleet Mass Analytics for PTA Excel Workflows (VP & VU)**

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/v1_Streamlit-1.47-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](v1-streamlit/)
[![PySide6](https://img.shields.io/badge/v2_PySide6-Desktop-41CD52?style=for-the-badge&logo=qt&logoColor=white)](v2-pyside6/)
[![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

</div>

---

## Overview

Automotive chassis engineering teams routinely compare successive **PTA (Plan Technique d'Application)** Excel workbooks across **VP (Passenger Vehicles)** and **VU (Utility Vehicles)** configurations to audit suspension spring reference changes and reference suspended mass shifts.

This repository unifies **both versions** of the Spring Change Detection tool:

- **[`v1-streamlit/`](v1-streamlit/)** — First version: interactive **Streamlit** web application with Plotly analytics, dual VP/VU composite-key diffing, embedded chart viewing, and styled Excel export.
- **[`v2-pyside6/`](v2-pyside6/)** — Second version: standalone **PySide6** desktop application with sidebar workflow navigation, unique motors analysis, onboarding video, and PyInstaller `.exe` packaging.

<div align="center">
  <img src="assets/project-preview.gif" alt="Spring Change Detection — v1 Streamlit to v2 PySide6 Demo" width="800" />
  <br />
  <sub><a href="assets/project-demo.mp4">▶ Watch Full HD Demo (1280×720 MP4, 19s)</a></sub>
</div>

---

## Version Comparison

| Feature | [v1 — Streamlit Web App](v1-streamlit/) | [v2 — PySide6 Desktop App](v2-pyside6/) |
| :--- | :--- | :--- |
| **Interface** | Browser-based Streamlit UI | Native desktop GUI (Qt / PySide6) |
| **Primary Stack** | Streamlit 1.47, Pandas 2.3, Plotly 6.2, OpenPyXL | PySide6, Pandas, Matplotlib, NumPy, OpenPyXL |
| **Workflow** | Upload → Analysis → Results & Export | Guide → Upload → Analysis (incl. unique motors) → Results |
| **Packaging** | Local web app (`streamlit run src/app.py`) | Standalone desktop binary via PyInstaller |
| **Docs & Assets** | [`v1-streamlit/README.md`](v1-streamlit/README.md) | [`v2-pyside6/README.md`](v2-pyside6/README.md) |

---

## Quick Start

### Run v1 — Streamlit (Web)

```bash
cd v1-streamlit
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run src/app.py
```

### Run v2 — PySide6 (Desktop)

```bash
cd v2-pyside6
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

> See [`v2-pyside6/README.md`](v2-pyside6/README.md) for the PyInstaller command to build a standalone executable.

---

## Repository Structure

```text
Spring-Change-Detection-PySide6-application/
├── assets/
│   ├── project-demo.mp4       # Full HD showcase video (v1 -> v2 migration, 19s)
│   └── project-preview.gif    # Animated README preview loop
├── v1-streamlit/              # Version 1 — Streamlit web application (full history preserved)
│   ├── assets/demo.gif
│   ├── images/
│   ├── notebook/Tests.ipynb
│   ├── src/
│   └── README.md
├── v2-pyside6/                # Version 2 — PySide6 desktop application (full history preserved)
│   ├── assets/demo.gif        # Animated v2 desktop workflow preview
│   ├── gui/
│   ├── images/
│   ├── resources/
│   ├── utils/
│   ├── video/
│   ├── data_processing.py
│   ├── main.py
│   └── README.md
├── LICENSE
└── README.md
```

---

## Author

**Skikri Hassane** — AI & Data Science Engineer

[![GitHub](https://img.shields.io/badge/GitHub-SkikriHassane01-181717?style=flat-square&logo=github)](https://github.com/SkikriHassane01)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Hassane_Skikri-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/hassane-skikri/)
