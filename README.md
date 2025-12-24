<div align="center">

# Spring Change Detection Application

**Automated Automotive Suspension Spring Change Detection & Fleet Mass Analytics for PTA Excel Workflows (VP & VU)**

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.47-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Pandas](https://img.shields.io/badge/Pandas-2.3-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-6.2-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)
[![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

</div>

---

## Live Demo

<div align="center">
  <img src="assets/demo.gif" alt="Spring Change Detection Interactive Demo" width="800" />
</div>

---

## Problem Statement

Automotive chassis engineering teams routinely compare successive **PTA (Plan Technique d'Application)** Excel workbooks across **VP (Passenger Vehicles)** and **VU (Utility Vehicles)** configurations to audit suspension spring reference changes and reference suspended mass shifts.

Manual spreadsheet comparison across hundreds of vehicle trims, duplicate composite keys, multi-sheet workbooks, and embedded engineering charts is slow and error-prone. **Spring Change Detection** automates the entire comparison pipeline—validating Excel inputs, matching vehicle configurations deterministically, highlighting every new vehicle and spring reference change, visualizing fleet mass deltas, and exporting a color-coded workbook that preserves all original sheets and embedded charts.

---

## System Architecture

```mermaid
flowchart LR
    A["Old & New PTA Excel (.xlsx/.xls)"] --> B["FileHandler Validation"]
    B --> C["Data Cleaning & Normalization"]
    C --> D["Composite Key Sequencing (VP / VU)"]
    D --> E["Full Outer Merge & Diff Engine"]
    E --> F["Interactive KPI & Plotly Analytics"]
    E --> G["Color-Coded Multi-Tab Results UI"]
    E --> H["OpenPyXL Styled Report Export"]
```

---

## Key Features

- **Dual Vehicle Mode Support (`VP` & `VU`)**: Automatically selects composite configuration key columns (`Moteur`, `Boite`, `Niveau`, chassis options) based on PTA category.
- **Deterministic Duplicate Handling**: Sequences identical configuration keys (`__seq`) prior to full outer merging so repeated trims align accurately without Cartesian inflation.
- **Automated Change Classification**: Labels every vehicle configuration as `New`, `Spring Changed`, or `Unchanged` with exact Excel row traceability (`Cell ID Old` / `Cell ID New`).
- **Interactive Fleet Analytics**: Real-time KPI cards (total vehicles, change ratio, net fleet mass delta in kg) paired with Plotly distribution charts.
- **Multi-Sheet & Embedded Chart Viewer**: Inspects all workbook tabs alongside embedded Excel charts (including *Assiette Théorique* graphs) directly in the browser.
- **Format-Preserving Excel Export**: Generates a downloadable `.xlsx` report preserving all original sheets while applying conditional row highlighting (`#FF5733` for New vehicles, `#B4C6E7` for Spring Changes).

---

## Tech Stack

| Layer | Technology | Role |
| :--- | :--- | :--- |
| **Web UI** | Streamlit 1.47 | 3-step guided workflow, tabbed sheet explorer, live file uploads |
| **Data Engine** | Pandas 2.3, NumPy | DataFrame normalization, composite-key merging, mass/reference diffing |
| **Excel I/O** | OpenPyXL 3.1 | Multi-sheet parsing, embedded chart extraction, color-coded `.xlsx` export |
| **Visualization** | Plotly 6.2 | Interactive pie & bar charts for mass status and change breakdown |

---

## Application Screenshots

| 1. Upload & Validation | 2. Analysis & Visualization | 3. Highlighted Results & Export |
| :---: | :---: | :---: |
| ![Upload PTA Files](images/1_uploads.png) | ![Data Analysis](images/2_analysis.png) | ![Results Dashboard](images/3_results.png) |

---

## Quick Start

### Prerequisites

- Python `3.11+`
- `pip` or `poetry`

### Installation & Run

```bash
# 1. Clone the repository
git clone https://github.com/SkikriHassane01/Spring-Change-Detection-Application.git
cd Spring-Change-Detection-Application

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the Streamlit application
streamlit run src/app.py
```

Open `http://localhost:8501` in your browser, select **VP** or **VU**, upload your old and new PTA Excel files (containing a `PTA` worksheet), inspect the analytics, and export the highlighted Excel report.

---

## Project Structure

```text
Spring-Change-Detection-Application/
├── assets/
│   └── demo.gif                  # Animated showcase loop
├── images/                       # Workflow screenshots
├── notebook/
│   └── Tests.ipynb               # Exploratory data & merge validation notebook
├── src/
│   ├── app.py                    # Main Streamlit application entry point
│   ├── config.py                 # Page settings, PTA schemas, VP/VU key definitions
│   ├── data_processing.py        # Normalization, composite-key merge & classification
│   ├── file_handler.py           # Excel validation & OpenPyXL highlighted export
│   ├── icon_processing.py        # Multi-size .ico asset builder
│   ├── ui/
│   │   ├── sidebar.py            # Step-by-step workflow navigation
│   │   ├── uploads.py            # Dual PTA Excel uploader & preview
│   │   ├── analysis.py           # KPI overview & Plotly charts
│   │   ├── results.py            # Tabbed sheet viewer, embedded charts & download
│   │   └── styles.py             # Shared UI color & style constants
│   └── utils/
│       ├── session_state.py      # Centralized Streamlit session state manager
│       └── load_lottie.py        # Cached Lottie JSON loader
├── pyproject.toml
├── requirements.txt
└── LICENSE
```

---

## Author

**Skikri Hassane** — AI & Data Science Engineer

[![GitHub](https://img.shields.io/badge/GitHub-SkikriHassane01-181717?style=flat-square&logo=github)](https://github.com/SkikriHassane01)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Hassane_Skikri-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/hassane-skikri/)
