# IPL 2026 Statistics Analyzer

A comprehensive Python project for analyzing IPL 2026 cricket statistics using pandas and matplotlib.

## Project Overview

This project provides a complete data analysis toolkit for the IPL (Indian Premier League) 2026 season. It includes real statistical data from the tournament and offers various visualization and analysis capabilities.

## Project Highlights (IPL 2026)

- **Dates**: 28 March – 31 May 2026
- **Champions**: Royal Challengers Bengaluru (2nd consecutive title)
- **Runners-up**: Gujarat Titans
- **Final**: RCB 161/5 beat GT 155/8 by 5 wickets at Narendra Modi Stadium
- **Player of the Final**: Virat Kohli (75* off 42 balls)
- **MVP**: Vaibhav Sooryavanshi (Rajasthan Royals)
- **Orange Cap**: Vaibhav Sooryavanshi (RR) — 776 runs
- **Purple Cap**: Kagiso Rabada (GT) — 29 wickets
- **Playoff Teams**: RCB, GT, SRH, RR
- **Total Matches**: 74

## Features

- **Comprehensive Statistics**: Batting, bowling, fielding, and team performance data
- **Data Visualization**: Interactive charts and graphs using matplotlib and seaborn
- **Performance Analytics**: Player comparisons, team rankings, and trend analysis
- **Export Capabilities**: Generate reports and save visualizations
- **Real IPL 2026 Data**: Based on actual tournament statistics

## Dataset Information

The project includes four main datasets:

### 1. Batting Statistics (`ipl_2026_batting_stats.csv`)
- **Orange Cap Winner**: Vaibhav Sooryavanshi (RR) leads with 776 runs, HS 103, SR 237.30, 72 sixes
- **Other top run-getters**: Shubman Gill (GT) 732, Sai Sudharsan (GT) 722, Virat Kohli (RCB) 675
- **Fields**: Player, Team, Matches, Runs, Average, Strike Rate, Fours, Sixes, Highest Score
- **Key Insights**: 15 top batsmen across all IPL teams

### 2. Bowling Statistics (`ipl_2026_bowling_stats.csv`)
- **Purple Cap Winner**: Kagiso Rabada (GT) with 29 wickets
- **Other top wicket-takers**: Bhuvneshwar Kumar (RCB) 28, Jofra Archer (RR) 25
- **Fields**: Player, Team, Matches, Wickets, Economy, Average, Strike Rate, Best Figures
- **Key Insights**: Top 15 bowlers including pace and spin specialists

### 3. Fielding Statistics (`ipl_2026_fielding_stats.csv`)
- **Best Fielder**: Naman Dhir (MI) with 13 catches
- **Fields**: Player, Team, Matches, Catches, Run Outs, Dismissals
- **Key Insights**: Top 10 fielders showcasing safe hands

### 4. Team Statistics (`ipl_2026_team_stats.csv`)
- **Champions**: Royal Challengers Bengaluru defeated Gujarat Titans in the final
- **Fields**: Team, Position, Matches, Won, Lost, Points, NRR, Total Runs, Wickets, Highest Total
- **Key Insights**: Complete league standings and performance metrics

## Installation Requirements

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime
```

## Quick Start Guide

### 1. Load the Data

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load datasets
batting_df = pd.read_csv('ipl_2026_batting_stats.csv')
bowling_df = pd.read_csv('ipl_2026_bowling_stats.csv')
fielding_df = pd.read_csv('ipl_2026_fielding_stats.csv')
team_df = pd.read_csv('ipl_2026_team_stats.csv')

print("Data loaded successfully!")
print(f"Batting data shape: {batting_df.shape}")
print(f"Bowling data shape: {bowling_df.shape}")
### 2. Basic Analysis Examples

#### Top Run Scorers Analysis

```python
# Display top 10 run scorers
top_batsmen = batting_df.nlargest(10, 'Runs')[['Player', 'Team', 'Runs', 'Average', 'Strike_Rate']]
print("Top 10 Run Scorers:")
print(top_batsmen)

# Visualize top scorers
plt.figure(figsize=(12, 6))
plt.bar(top_batsmen['Player'], top_batsmen['Runs'])
plt.title('IPL 2026 - Top 10 Run Scorers')
plt.xlabel('Players')
plt.ylabel('Runs')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

#### Bowling Analysis

```python
# Top wicket takers
top_bowlers = bowling_df.nlargest(10, 'Wickets')[['Player', 'Team', 'Wickets', 'Economy', 'Average']]
print("Top 10 Wicket Takers:")
print(top_bowlers)

# Economy vs Wickets scatter plot
plt.figure(figsize=(12, 8))
colors = plt.cm.viridis(range(len(bowling_df)))
scatter = plt.scatter(bowling_df['Economy'], bowling_df['Wickets'],
                     c=colors, s=100, alpha=0.7)

# Add bowler labels
for i, bowler in enumerate(bowling_df['Player']):
    plt.annotate(bowler, (bowling_df['Economy'][i], bowling_df['Wickets'][i]),
                xytext=(5, 5), textcoords='offset points', fontsize=8)

plt.xlabel('Economy Rate')
plt.ylabel('Wickets Taken')
plt.title('IPL 2026: Bowling Efficiency Analysis')
plt.grid(True, alpha=0.3)

# Add efficiency quadrants
plt.axhline(y=bowling_df['Wickets'].median(), color='red', linestyle='--', alpha=0.5)
plt.axvline(x=bowling_df['Economy'].median(), color='red', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.show()
```

#### Batting Efficiency Analysis (Average vs Strike Rate)

```python
def batting_efficiency_analysis():
    """Analyze batting efficiency"""
    plt.figure(figsize=(12, 8))

    colors = plt.cm.plasma(range(len(batting_df)))
    scatter = plt.scatter(batting_df['Average'], batting_df['Strike_Rate'],
                         c=colors, s=batting_df['Runs']/10, alpha=0.7)

    # Add player labels
    for i, player in enumerate(batting_df['Player']):
        plt.annotate(player, (batting_df['Average'][i], batting_df['Strike_Rate'][i]),
                    xytext=(5, 5), textcoords='offset points', fontsize=8)

    plt.xlabel('Batting Average')
    plt.ylabel('Strike Rate')
    plt.title('IPL 2026: Batting Efficiency Analysis\n(Bubble size represents total runs)')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

batting_efficiency_analysis()
```
## Key Tournament Highlights

### Tournament Summary

- **Winner**: Royal Challengers Bengaluru (second consecutive IPL title)
- **Runner-up**: Gujarat Titans
- **Orange Cap**: Vaibhav Sooryavanshi (RR) - 776 runs
- **Purple Cap**: Kagiso Rabada (GT) - 29 wickets
- **MVP**: Vaibhav Sooryavanshi (RR)
- **Final**: RCB 161/5 beat GT 155/8 by 5 wickets (Player of the Match: Virat Kohli, 75* off 42)

### Notable Records

- **Highest Strike Rate**: Vaibhav Sooryavanshi (RR) - 237.30 (min. 20 balls faced)
- **Most Sixes**: Vaibhav Sooryavanshi (RR) - 72 sixes
- **Highest Average**: Ravindra Jadeja (RR) - 66.50
- **Best Economy**: Sunil Narine (KKR) - 6.64
- **Best Bowling Average**: Travis Head (SRH) - 7.00 (min. 24 balls bowled)

### Team Performance Insights

- **Royal Challengers Bengaluru** topped the league stage with 18 points (+0.783 NRR) and won the title
- **Gujarat Titans** finished second with 18 points (+0.695 NRR) and reached the final
- **Sunrisers Hyderabad** finished third with 16 points (+0.524 NRR)
- **Rajasthan Royals** grabbed the fourth and final playoff berth, edging out Mumbai Indians on NRR
- **RCB** became only the third franchise after CSK and MI to retain the IPL title

## Project Extensions

### Possible Enhancements

1. **Predictive Modeling**: Predict player performance for next season
2. **Interactive Dashboards**: Create web-based dashboards using Plotly/Dash
3. **Real-time Updates**: Connect to live APIs for current match data
4. **Advanced Analytics**: Machine learning models for team selection
5. **Comparison Tools**: Historical IPL data comparison

### Additional Visualizations

1. **Heatmaps**: Team vs team performance
2. **Radar Charts**: Player skill comparison
3. **Timeline Analysis**: Performance trends throughout the season
4. **Network Graphs**: Player-team relationships

## Using This Project for CBSE Class 12 IP / CS

This project works well as a Class 12 **Informatics Practices (IP)** / **Computer Science (CS)** board project. It demonstrates the full data-analysis workflow that examiners look for: data collection → cleaning → analysis → visualization → reporting.

**What to include in your project file:**
- Title page with your name, school, class (XII), subject (IP/CS), academic year 2026–27, and teacher's name.
- Brief introduction and objectives (data analysis of IPL 2026 cricket statistics).
- Software & hardware requirements (Python 3.8+, pandas, matplotlib, seaborn, numpy).
- Code listing or screenshots of `ipl_analyzer.py` and the interactive menu output.
- Screenshots of charts: top batsmen, bowling analysis, team performance.
- The exported `ipl_2026_analysis_report.txt` as a sample output.
- A short "learning outcomes" section describing what you learned (pandas, matplotlib, file handling, exception handling).
- Bibliography listing data sources (Wikipedia, Wisden, BBC Sport, iplt20.com, ESPNcricinfo).

**Customize it for extra credit:**
- Add a feature to save charts as images (`plt.savefig()`). *(Already included — charts auto-save as PNG)*
- Export tables to CSV/Excel (`df.to_csv()`). *(Already included — menu option `e`)*
- Add input validation to the menu. *(Already included)*
- Build a simple `tkinter` GUI on top of `IPLAnalyzer`. *(Already included — run `python ipl_gui.py`)*
- Collect your own season data and replace the CSV files.

## Data Sources
## Data Sources

This project uses real IPL 2026 statistics compiled from:
- ESPN Cricinfo
- NDTV Sports
- Cricbuzz
- Official IPL sources (iplt20.com)
- Wisden
- BBC Sport

## License

This project is for educational and analytical purposes.

---

**Happy Analyzing! 🏏📊**
```