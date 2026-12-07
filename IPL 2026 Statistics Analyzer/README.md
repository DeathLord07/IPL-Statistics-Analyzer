# IPL 2026 Statistics Analyzer — Class 12 IP & CS Python Project (CBSE Practical)

**IPL 2026 Statistics Analyzer** is a complete, ready-to-submit Python project for CBSE Class 12 **Informatics Practices (IP)** and **Computer Science (CS)** practical examinations. Built with **pandas**, **matplotlib**, and **seaborn**, this cricket statistics analyzer processes real IPL 2026 data to deliver batting, bowling, fielding, and team performance insights through an interactive command-line interface and a lightweight **tkinter GUI**.

If you are searching for an **IPL 2026 Python project**, **Class 12 IP project idea**, **CBSE CS practical project**, or a **cricket statistics analyzer using pandas**, this project is designed for you.

---

## 📑 Table of Contents

- [About the Project](#about-the-project)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [Dataset Details](#dataset-details)
- [Installation & Setup](#installation--setup)
- [How to Run](#how-to-run)
- [Menu Options](#menu-options)
- 🎓 Class 12 IP / CS Project Guide](#-class-12-ip--cs-project-guide)
- [Learning Outcomes](#learning-outcomes)
- [Project Extensions for Extra Marks](#project-extensions-for-extra-marks)
- [FAQ — Frequently Asked Questions](#faq---frequently-asked-questions)
- [Project Structure](#project-structure)
- [References](#references)

---

## 🏏 About the Project

The **IPL 2026 Statistics Analyzer** is a data analysis toolkit for the Indian Premier League 2026 season (TATA IPL 2026, 28 March – 31 May 2026). It loads real tournament statistics from CSV files, performs descriptive analysis using **pandas DataFrames**, generates visualizations with **matplotlib** and **seaborn**, and exports text reports.

**Confirmed IPL 2026 results included:**
- **Champion:** Royal Challengers Bengaluru (2nd consecutive title)
- **Runner-up:** Gujarat Titans
- **Orange Cap:** Vaibhav Sooryavanshi (RR) — 776 runs
- **Purple Cap:** Kagiso Rabada (GT) — 29 wickets
- **MVP:** Vaibhav Sooryavanshi (RR)
- **Playoff Teams:** RCB, GT, SRH, RR

This project is ideal for students looking for a **Python cricket project**, **IPL data analysis project**, or **Class 12 Informatics Practices project file**.

---

## 🚀 Key Features

| Feature | Description |
|---------|-------------|
| 📊 Tournament Summary | Champion, runner-up, Orange/Purple Cap, points table |
| 🏏 Top Performers | Top batsmen, bowlers, fielders, and teams |
| 📈 Data Visualization | Bar charts, scatter plots, pie charts (saved as PNG) |
| 💾 CSV Export | Export top performer tables to CSV files |
| 🔍 Player Search | Search any player across batting, bowling, fielding |
| 🏟️ Team Filter | View all players from a specific team |
| 📋 Dataset Info | Shape, columns, and data types of all CSVs |
| 📊 Min Matches Filter | Filter players by matches played |
| 📖 Column Descriptions | Full data dictionary for all datasets |
| 📄 Report Generation | Export comprehensive text analysis report |
| 🖥️ tkinter GUI | Optional graphical user interface (`ipl_gui.py`) |
| ✅ Input Validation | Robust menu and input error handling |

---

## 🛠 Technology Stack

- **Language:** Python 3.8+
- **Data Analysis:** pandas
- **Visualization:** matplotlib, seaborn
- **GUI:** tkinter (built-in with Python)
- **Data Format:** CSV
- **IDE/Editor:** Any text editor or IDE (VS Code, PyCharm, IDLE)

---

## 📁 Dataset Details

The project includes four real IPL 2026 CSV datasets:

| File | Contents | Rows |
|------|----------|------|
| `ipl_2026_batting_stats.csv` | Player, Team, Matches, Runs, Average, Strike_Rate, Fours, Sixes, Highest_Score | 15 |
| `ipl_2026_bowling_stats.csv` | Player, Team, Matches, Wickets, Economy, Average, Strike_Rate, Best_Figures | 15 |
| `ipl_2026_fielding_stats.csv` | Player, Team, Matches, Catches, Run_Outs, Dismissals | 10 |
| `ipl_2026_team_stats.csv` | Team, Position, Matches, Won, Lost, Points, NRR, Total_Runs, Total_Wickets, Highest_Total | 10 |

---

## ⚙ Installation & Setup

### Prerequisites

Install the required Python libraries:

```bash
pip install pandas matplotlib seaborn numpy
```

### Step-by-Step

1. Download or clone this project folder.
2. Ensure all CSV files and Python scripts are in the **same directory**.
3. Run the CLI version:
   ```bash
   python ipl_analyzer.py
   ```
4. Or run the GUI version:
   ```bash
   python ipl_gui.py
   ```

> **Note:** `tkinter` comes bundled with Python on most systems. If charts do not display on Linux, install `sudo apt-get install python3-tk`.

---

## 🖥 How to Run

**Option A — Command Line Interface (Recommended for project files):**

```bash
python ipl_analyzer.py
```

**Option B — Graphical User Interface:**

```bash
python ipl_gui.py
```

The CLI menu lets you view summaries, top performers, charts, search players, filter teams, export CSVs, and generate reports — perfect for capturing screenshots for your Class 12 project file.

---

## 📋 Menu Options

| Choice | Option | Purpose |
|--------|--------|---------|
| `1` | Tournament Summary | Champion, awards, top 4 teams |
| `2` | Top Batting Performers | Leading run scorers |
| `3` | Top Bowling Performers | Leading wicket takers |
| `4` | Top Fielding Performers | Best fielders by catches |
| `5` | Top Teams (Points Table) | Full league standings |
| `6` | Visualize Top Batsmen | Charts saved as PNG |
| `7` | Visualize Bowling Analysis | Bowling charts saved as PNG |
| `8` | Team Analysis | Complete team performance charts |
| `9` | Compare Players | Side-by-side batsman/bowler comparison |
| `e` | Export Top Performers to CSV | Save tables to CSV files |
| `s` | Search Player by Name | Find player across all datasets |
| `t` | Filter by Team | Team-wise player listing |
| `i` | Dataset Information | Shape, columns, data types |
| `m` | Filter by Minimum Matches | Players with ≥ N matches |
| `d` | Column Descriptions | Data dictionary |
| `c` | Clear Screen | Clear console |
| `0` | Generate Report | Export text report |
| `x` | Exit | Close application |

---

## 🎓 Class 12 IP / CS Project Guide

This project is specifically designed for **CBSE Class 12 Informatics Practices (065)** and **Computer Science (083)** practical project submissions. Below is a step-by-step guide to adapt it for your board project.

### 1. Project Title Suggestions
- "IPL 2026 Statistics Analyzer using Python and pandas"
- "Cricket Data Analysis Project: IPL 2026 with matplotlib"
- "Sports Statistics Analyzer — IPL 2026 (Python, pandas, seaborn)"

### 2. What to Include in Your Project File
- **Title page:** Your name, school, class (XII), subject (IP/CS), academic year 2026–27, teacher's name
- **Introduction:** Brief description of IPL 2026 and the need for sports data analysis
- **Objectives:** List what your project achieves (loading CSV, analyzing, visualizing, reporting)
- **Software & Hardware Requirements:** Python 3.8+, pandas, matplotlib, seaborn, numpy
- **Code Listing:** Screenshots or printouts of `ipl_analyzer.py` and `ipl_gui.py`
- **Output Screenshots:** Menu interface, tournament summary, charts, exported `.txt` report
- **Learning Outcomes:** What you learned (pandas, matplotlib, file handling, exception handling, GUI programming)
- **Bibliography:** Data sources (Wikipedia, Wisden, BBC Sport, iplt20.com, ESPNcricinfo)

### 3. Sample Declaration Text for Project File
> "I hereby declare that the project 'IPL 2026 Statistics Analyzer' is my own original work prepared for the CBSE Class 12 Informatics Practices / Computer Science practical examination. The data used is compiled from public IPL 2026 statistics, and the code has been developed using Python with pandas and matplotlib."

---

## 📚 Learning Outcomes

By working on this project, students demonstrate the following CBSE-aligned skills:

- **Data handling with pandas:** `read_csv`, DataFrame creation, `nlargest`, `idxmax`, filtering, aggregation
- **Data visualization:** Bar charts, scatter plots, pie charts using matplotlib and seaborn
- **File handling:** Reading CSVs, writing text reports with `datetime` stamps, exporting DataFrames to CSV
- **Modular programming:** Reusable `IPLAnalyzer` class with methods
- **Interactive CLI:** Menu-driven program with user input
- **Exception handling:** `FileNotFoundError`, `IndexError`, `ValueError`, input validation
- **GUI Programming:** tkinter-based desktop application (`ipl_gui.py`)

---

## 🔧 Project Extensions for Extra Marks

Add any of these to impress the practical examiner:

1. **Save charts as PNG images** — Already included (`plt.savefig()` before `plt.show()`)
2. **Export tables to CSV/Excel** — Already included (menu option `e`)
3. **Add input validation to the menu** — Already included
4. **Build a tkinter GUI** — Already included — run `python ipl_gui.py`
5. **Add a search bar** — Already included (menu option `s`)
6. **Collect your own season data** — Replace the CSV files with updated statistics
7. **Add more visualizations:** Head-to-head team comparison, player consistency charts
8. **Add a SQLite database** — Store and query match data using SQL

---

## ❓ FAQ — Frequently Asked Questions

**Q: Is this suitable for Class 12 IP and CS projects?**
A: Yes. It covers pandas, matplotlib, file handling, exception handling, and tkinter GUI — all core CBSE Class 12 IP/CS practical topics.

**Q: Do I need to install tkinter separately?**
A: No. tkinter comes built-in with Python on Windows and macOS. On Linux, you may need `sudo apt-get install python3-tk`.

**Q: Can I use my own IPL data?**
A: Yes. Replace the CSV files with your own data, keeping the same column headers, and re-run the analyzer.

**Q: How do I capture output for my project file?**
A: Run `python ipl_analyzer.py`, take screenshots of the menu, summary, charts, and exported report, and paste them into your project document.

**Q: What if I get a "ModuleNotFoundError"?**
A: Run `pip install pandas matplotlib seaborn numpy` to install missing libraries.

---

## 📂 Project Structure

```
ipl-2026-stats-analyzer/
├── ipl_analyzer.py              # Main CLI application (Python, pandas, matplotlib)
├── ipl_gui.py                   # Tkinter GUI wrapper
├── example_usage.py             # Example usage script
├── ipl_2026_batting_stats.csv   # Batting statistics (IPL 2026)
├── ipl_2026_bowling_stats.csv   # Bowling statistics (IPL 2026)
├── ipl_2026_fielding_stats.csv  # Fielding statistics (IPL 2026)
├── ipl_2026_team_stats.csv      # Team statistics (IPL 2026)
└── README.md                    # Project documentation
```

---

## 📚 References

- Official IPL statistics: iplt20.com
- ESPNcricinfo, Cricbuzz, NDTV Sports
- Wisden and BBC Sport — IPL 2026 season statistics
- Python official documentation: pandas, matplotlib, seaborn
- CBSE Class 12 Informatics Practices (065) and Computer Science (083) curriculum

---

<div align="center">

**IPL 2026 Statistics Analyzer — Ready for Class 12 IP & CBSE CS Practical Projects**

🏏 Built with Python • pandas • matplotlib • tkinter

</div>
