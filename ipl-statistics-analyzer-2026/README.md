# ipl-statistics-analyzer - IPL 2026 Statistics Analyzer

**ipl-statistics-analyzer** is a Python-based cricket data analysis project designed for CBSE Class 12 **Informatics Practices (IP)** practical examinations. Built with **pandas**, **matplotlib**, and **seaborn**, this project processes real IPL 2026 statistics to deliver batting, bowling, fielding, and team performance insights.

**Search Keywords:** IPL 2026 statistics analyzer, Class 12 IP project, CBSE practical, cricket data analysis, tkinter GUI, pandas project.

**Repository:** ipl-statistics-analyzer

**Also available:** [ipl-statistics-analyzer-2025](/ipl-statistics-analyzer-2025/README.md) - Original Class 12 IP/CS project with IPL 2025 data.

---

## 📁 Repository

- **Location:** `ipl-statistics-analyzer-2026/`
- **Upgraded version** with real IPL 2026 statistics and new tkinter GUI features
- **Also available:** [ipl-statistics-analyzer-2025](/ipl-statistics-analyzer-2025/README.md) - Original Class 12 IP/CS project with IPL 2025 data

---

## 📁 Repository Structure

```
ipl-statistics-analyzer-2026/
├── ipl_analyzer.py              # Main CLI application (17 methods)
├── ipl_gui.py                   # Tkinter GUI wrapper
├── example_usage.py             # Example usage script
├── ipl_2026_batting_stats.csv   # Batting statistics (IPL 2026)
├── ipl_2026_bowling_stats.csv   # Bowling statistics (IPL 2026)
├── ipl_2026_fielding_stats.csv  # Fielding statistics (IPL 2026)
├── ipl_2026_team_stats.csv      # Team statistics (IPL 2026)
├── ipl-2026-analyzer.md         # Design documentation
├── setup-guide.md               # Installation & student guidance
└── README.md                    # Project documentation
```

---

## 📋 Project Overview

This project builds a Python-based analyzer for the **Indian Premier League (IPL) 2026** season (TATA IPL 2026, 28 March – 31 May 2026), using pandas for data handling and matplotlib/seaborn for visualizations to derive insights on batting, bowling, fielding, and team performance.

**Confirmed IPL 2026 results included:**
- **Champion:** Royal Challengers Bengaluru (2nd consecutive title)
- **Runner-up:** Gujarat Titans
- **Orange Cap:** Vaibhav Sooryavanshi (RR) — 776 runs
- **Purple Cap:** Kagiso Rabada (GT) — 29 wickets
- **Playoff Teams:** RCB, GT, SRH, RR

---

## 🚀 Key Features

- Load and analyze IPL 2026 cricket statistics using pandas DataFrames
- Descriptive statistics: `nlargest`, `idxmax`, filtering, aggregation
- Data visualization with matplotlib and seaborn (bar, scatter, pie charts, auto-saved as PNG)
- Interactive CLI menu and tkinter GUI with dialogs (Search Player, Filter by Team, Dataset Info, Min Matches Filter, Column Descriptions, Clear Screen)
- CSV export functionality (menu option `e`)
- Text report export functionality
- Build a reusable Python module (IPLAnalyzer) and interactive CLI/tkinter GUI menu
- Robust input validation and error handling

---

## ⚙ Installation & Setup

Install dependencies:

```bash
pip install pandas matplotlib seaborn numpy
```

Ensure all CSV files and Python scripts are in the same folder, then run:

```bash
python ipl_analyzer.py    # CLI version
python ipl_gui.py         # GUI version (tkinter — built-in with Python)
```

> **Note:** `tkinter` comes bundled with Python on most systems. If charts do not display on Linux, install `sudo apt-get install python3-tk`.

---

## 📁 Dataset Description

- **Batting:** Player, Team, Matches, Runs, Average, Strike_Rate, Fours, Sixes, Highest_Score.
- **Bowling:** Player, Team, Matches, Wickets, Economy, Average, Strike_Rate, Best_Figures.
- **Fielding:** Player, Team, Matches, Catches, Run_Outs, Dismissals.
- **Teams:** Team, Position, Matches, Won, Lost, Points, NRR, Total_Runs, Total_Wickets, Highest_Total.

Expected CSV files in the project folder:
- `ipl_2026_batting_stats.csv`
- `ipl_2026_bowling_stats.csv`
- `ipl_2026_fielding_stats.csv`
- `ipl_2026_team_stats.csv`

---

## 📚 References

- Official IPL statistics: iplt20.com
- ESPNcricinfo, Cricbuzz, NDTV Sports
- Wisden and BBC Sport — IPL 2026 season statistics
- Python official documentation: pandas, matplotlib, seaborn

---

<div align="center">

**ipl-statistics-analyzer - IPL 2026 Statistics Analyzer**

</div>
