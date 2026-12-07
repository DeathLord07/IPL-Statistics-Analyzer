# Example usage of IPL 2026 Statistics Analyzer
# Real IPL 2026 season data (TATA IPL 2026, 28 March – 31 May 2026)

import pandas as pd
import matplotlib.pyplot as plt

# Quick start example
from ipl_analyzer import IPLAnalyzer

# Initialize the analyzer
analyzer = IPLAnalyzer()

# Show tournament summary
analyzer.display_summary()

# Display top performers
analyzer.top_performers('batting', 5)
analyzer.top_performers('bowling', 5)

# Create visualizations
analyzer.visualize_top_batsmen(10)
analyzer.visualize_bowling_analysis(10)
analyzer.team_analysis()

# Compare players (real IPL 2026 performers)
analyzer.compare_players('Vaibhav Sooryavanshi', 'Shubman Gill', 'batting')
analyzer.compare_players('Kagiso Rabada', 'Bhuvneshwar Kumar', 'bowling')

# Generate comprehensive report
analyzer.generate_report()

print("Analysis complete!")