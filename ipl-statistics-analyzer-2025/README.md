# ipl-statistics-analyzer - IPL 2025 Statistics Analyzer

**ipl-statistics-analyzer** is a Python-based cricket data analysis project designed for CBSE Class 12 **Informatics Practices (IP)** practical examinations. Built with **pandas** and **matplotlib**, this project processes real IPL 2025 statistics to deliver batting, bowling, fielding, and team performance insights.

**Search Keywords:** IPL 2025 statistics analyzer, Class 12 IP project, CBSE practical, cricket data analysis, pandas project.

**Repository:** ipl-statistics-analyzer

**Also available:** [ipl-statistics-analyzer-2026](/ipl-statistics-analyzer-2026/README.md) - Upgraded version with real IPL 2026 statistics and new tkinter GUI features.

---

## 📁 Repository

- **Location:** `ipl-statistics-analyzer-2025/`
- **Original Class 12 IP/CS project** with IPL 2025 data
- **Also available:** [ipl-statistics-analyzer-2026](/ipl-statistics-analyzer-2026/README.md) - Upgraded version with real IPL 2026 statistics and new tkinter GUI features

---

## 📁 Repository Structure

```
ipl-statistics-analyzer-2025/
├── ipl_analyzer.py              # Main CLI application
├── example_usage.py             # Example usage script
├── ipl_2025_batting_stats.csv   # Batting statistics (IPL 2025)
├── ipl_2025_bowling_stats.csv   # Bowling statistics (IPL 2025)
├── ipl_2025_fielding_stats.csv  # Fielding statistics (IPL 2025)
├── ipl_2025_team_stats.csv      # Team statistics (IPL 2025)
└── README.md                    # Project documentation
```

---

## 📋 Project Overview

This project builds a Python-based analyzer for the **Indian Premier League (IPL) 2025** season, using pandas for data handling and matplotlib/seaborn for visualizations to derive insights on batting, bowling, fielding, and team performance.

**Confirmed IPL 2025 results included:**
- **Champion:** Chennai Super Kings
- **Runner-up:** Punjab Kings
- **Orange Cap:** Sai Sudharsan (GT) — 759 runs
- **Purple Cap:** Prasidh Krishna (GT) — 25 wickets

---

## 🚀 Key Features

- Load and analyze IPL 2025 cricket statistics using pandas DataFrames
- Descriptive statistics: `nlargest`, `idxmax`, filtering, aggregation
- Data visualization with matplotlib and seaborn (bar, scatter, pie charts)
- Interactive console menu for quick exploration
- Text report export functionality
- Build a reusable Python module (IPLAnalyzer) and an interactive CLI menu

---

## ⚙ Installation & Setup

Install dependencies:

```bash
pip install pandas matplotlib seaborn numpy
```

Ensure all CSV files and Python scripts are in the same folder, then run:

```bash
python ipl_analyzer.py
```

---

## 📁 Dataset Description

- **Batting:** Player, Team, Matches, Runs, Average, Strike_Rate, Fours, Sixes, Highest_Score.
- **Bowling:** Player, Team, Matches, Wickets, Economy, Average, Strike_Rate, Best_Figures.
- **Fielding:** Player, Team, Matches, Catches, Run_Outs, Dismissals.
- **Teams:** Team, Position, Matches, Won, Lost, Points, NRR, Total_Runs, Total_Wickets, Highest_Total.

Expected CSV files in the project folder:
- `ipl_2025_batting_stats.csv`
- `ipl_2025_bowling_stats.csv`
- `ipl_2025_fielding_stats.csv`
- `ipl_2025_team_stats.csv`

---

## 📚 References

- Official cricket statistics websites (e.g., ESPNCricinfo, Cricbuzz, NDTV Sports).
- Python official documentation for pandas and matplotlib libraries.
- IPL 2025 season statistics from official sources.

---

<div align="center">

**ipl-statistics-analyzer - IPL 2025 Statistics Analyzer**

</div>
