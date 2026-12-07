# IPL 2026 Statistics Analyzer — Installation & Setup Guide (Class 12 IP / CS Project)

## 📋 Overview

This setup guide helps you install and run the **IPL 2026 Statistics Analyzer**, a Python-based cricket data analysis project designed for **CBSE Class 12 Informatics Practices (IP)** and **Computer Science (CS)** practical submissions. It uses **pandas**, **matplotlib**, **seaborn**, and **tkinter** to analyze real IPL 2026 statistics.

Whether you are looking for an **IPL 2026 Python project setup**, **Class 12 IP project installation guide**, or a **cricket statistics analyzer tutorial**, this page covers everything you need.

---

## 🖥 System Requirements

| Requirement | Specification |
|-------------|---------------|
| **Python** | 3.8 or higher |
| **Operating System** | Windows 10/11, macOS, or Linux |
| **RAM** | 4 GB minimum (8 GB recommended) |
| **Disk Space** | ~100 MB free |
| **Libraries** | pandas, matplotlib, seaborn, numpy |

---

## 📦 Required Libraries

Install the following Python packages using pip:

```bash
pip install pandas matplotlib seaborn numpy
```

Or install all at once:

```bash
pip install pandas matplotlib seaborn numpy
```

For **Anaconda** users:

```bash
conda install pandas matplotlib seaborn numpy
```

---

## 📥 Installation Steps

### Step 1: Download Project Files

Ensure you have all the following files in your project directory:

| File | Description |
|------|-------------|
| `ipl_analyzer.py` | Main CLI application |
| `ipl_gui.py` | Tkinter GUI wrapper |
| `example_usage.py` | Example usage script |
| `ipl_2026_batting_stats.csv` | Batting statistics |
| `ipl_2026_bowling_stats.csv` | Bowling statistics |
| `ipl_2026_fielding_stats.csv` | Fielding statistics |
| `ipl_2026_team_stats.csv` | Team statistics |
| `README.md` | Documentation |

### Step 2: Verify Installation

Run this command to verify all dependencies are installed:

```python
python -c "import pandas, matplotlib, seaborn, numpy; print('All dependencies installed successfully!')"
```

### Step 3: Run the Application

**CLI Version:**

```bash
python ipl_analyzer.py
```

**GUI Version:**

```bash
python ipl_gui.py
```

> **Note:** `tkinter` comes bundled with Python on Windows and macOS. Linux users may need `sudo apt-get install python3-tk`.

---

## 🖥 Usage Instructions

### Interactive Menu (CLI)

When you run `ipl_analyzer.py`, you will see a menu with the following options:

| Choice | Option | Description |
|--------|--------|-------------|
| `1` | Tournament Summary | View champion, awards, top teams |
| `2` | Top Batting Performers | Leading run scorers |
| `3` | Top Bowling Performers | Leading wicket takers |
| `4` | Top Fielding Performers | Best fielders by catches |
| `5` | Top Teams (Points Table) | League standings |
| `6` | Visualize Top Batsmen | Charts saved as PNG |
| `7` | Visualize Bowling Analysis | Bowling charts saved as PNG |
| `8` | Team Analysis | Complete team performance charts |
| `9` | Compare Players | Side-by-side player comparison |
| `e` | Export Top Performers to CSV | Save tables to CSV |
| `s` | Search Player by Name | Find player across datasets |
| `t` | Filter by Team | Team-wise player listing |
| `i` | Dataset Information | Shape, columns, data types |
| `m` | Filter by Minimum Matches | Players with ≥ N matches |
| `d` | Column Descriptions | Data dictionary |
| `c` | Clear Screen | Clear console |
| `0` | Generate Report | Export text report |
| `x` | Exit | Close application |

### Programmatic Usage

```python
from ipl_analyzer import IPLAnalyzer

# Initialize
analyzer = IPLAnalyzer()

# Get summary
analyzer.display_summary()

# View top performers
analyzer.top_performers('batting', 10)
analyzer.top_performers('bowling', 10)

# Create visualizations
analyzer.visualize_top_batsmen()
analyzer.team_analysis()

# Compare players
analyzer.compare_players('Vaibhav Sooryavanshi', 'Shubman Gill', 'batting')
```

---

## 🎓 Using This Project for CBSE Class 12 IP / CS

This project is suitable for Class 12 **Informatics Practices (065)** and **Computer Science (083)** practical project submissions. It covers the core skills assessed in the CBSE project and viva:

- **Data handling with pandas** — read_csv, DataFrame, nlargest, idxmax, filtering
- **Visualization with matplotlib/seaborn** — bar, scatter, pie charts
- **File handling** — writing a text report, datetime stamps
- **Modular programming** — reusable `IPLAnalyzer` class with methods
- **Interactive CLI** — menu-driven program with input and exception handling
- **GUI Programming** — tkinter desktop application

### Steps to Make It Your Own

1. Update the cover page of your project file with your name, school, roll number, and teacher's name.
2. Use the provided IPL 2026 CSV files or collect your own sports/IPL data and replace the CSVs (keep column names identical).
3. Run the program, capture screenshots of the menu, tournament summary, charts, and the exported `.txt` report; paste these into your project file.
4. Add at least one extension (e.g., save charts as images, export top performers to CSV, add input validation, or build a tkinter GUI) and document it — this adds value for the practical examiner.
5. Be ready to explain how each function works during the viva.

### Sample Declaration Text for Project File

> "I hereby declare that the project 'IPL 2026 Statistics Analyzer' is my own original work prepared for the CBSE Class 12 Informatics Practices / Computer Science practical examination. The data used is compiled from public IPL 2026 statistics, and the code has been developed using Python with pandas and matplotlib."

---

## 🔧 Troubleshooting

### Common Issues and Solutions

#### 1. Import Error

**Error:** `ModuleNotFoundError: No module named 'pandas'`

**Solution:** Install missing packages using pip:

```bash
pip install pandas matplotlib seaborn numpy
```

#### 2. File Not Found Error

**Error:** `FileNotFoundError: [Errno 2] No such file or directory: 'ipl_2026_batting_stats.csv'`

**Solution:** Ensure all CSV files are in the same directory as the Python script.

#### 3. Display Issues (Charts Not Showing)

**Error:** Charts not displaying properly

**Solution:** Install additional backend for matplotlib:

```bash
pip install tkinter
```

For Linux users:

```bash
sudo apt-get install python3-tk
```

#### 4. Memory Issues

**Error:** Out of memory errors

**Solution:** Close other applications and ensure you have at least 4 GB RAM available.

---

## ⚡ Performance Tips

1. Close unused applications before running large visualizations.
2. Use smaller datasets for testing (modify the `n` parameter in functions).
3. Save plots to files instead of displaying for better performance:

   ```python
   plt.savefig('chart.png')
   plt.close()
   ```

---

## 🛠 Advanced Configuration

### Customizing Visualizations

You can modify the chart styles in the `IPLAnalyzer` class:

```python
# Change color scheme
sns.set_palette("viridis")

# Modify figure size
plt.figure(figsize=(15, 10))

# Change plot style
plt.style.use('seaborn')
```

### Adding New Features

To add new analysis functions, extend the `IPLAnalyzer` class:

```python
def your_custom_analysis(self):
    # Your analysis code here
    pass
```

---

## 📊 Data Sources and Updates

The project uses real IPL 2026 statistics from:

- ESPNCricinfo
- NDTV Sports
- Cricbuzz
- Official IPL sources (iplt20.com)
- Wisden and BBC Sport

### To Update with Newer Data

1. Replace the CSV files with updated statistics.
2. Ensure column names match the existing format.
3. Re-run the analyzer.

---

## 📂 File Structure

```
ipl-2026-analyzer/
├── ipl_analyzer.py              # Main CLI application
├── ipl_gui.py                   # Tkinter GUI wrapper
├── example_usage.py             # Example usage script
├── ipl_2026_batting_stats.csv   # Batting statistics
├── ipl_2026_bowling_stats.csv   # Bowling statistics
├── ipl_2026_fielding_stats.csv  # Fielding statistics
├── ipl_2026_team_stats.csv      # Team statistics
└── README.md                    # Documentation
```

---

## 💬 Support

For issues or questions:

1. Check this setup guide
2. Verify all files are present
3. Ensure Python and required packages are properly installed
4. Check that CSV files contain valid data

---

## ℹ Version Information

- **Project Version:** 1.0
- **Python Compatibility:** 3.7+
- **Last Updated:** May 2026
- **Data Coverage:** IPL 2026 complete season

---

<div align="center">

**IPL 2026 Statistics Analyzer Setup Guide — For Class 12 IP & CBSE CS Students**

🏏 Built with Python • pandas • matplotlib • tkinter

</div>
