#!/usr/bin/env python3
"""
IPL 2026 Statistics Analyzer - GUI Version
==========================================
A lightweight Tkinter GUI wrapper around IPLAnalyzer for Class 12 IP/CS projects.
tkinter comes bundled with Python, so no extra installation is needed.

Usage:
    python ipl_gui.py
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from contextlib import redirect_stdout
import io

from ipl_analyzer import IPLAnalyzer


class IPLGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("IPL 2026 Statistics Analyzer - GUI")
        self.root.geometry("920x680")

        try:
            self.analyzer = IPLAnalyzer()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load data:\n{e}")
            root.destroy()
            return

        self.build_ui()

    def build_ui(self):
        # Title bar
        title = tk.Label(self.root, text="🏏 IPL 2026 Statistics Analyzer (GUI)",
                         font=("Arial", 16, "bold"), bg="#1e3a8a", fg="white", pady=10)
        title.pack(fill=tk.X)

        # Button frame
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        buttons = [
            ("Tournament Summary", self.show_summary),
            ("Top Batsmen", self.show_batting),
            ("Top Bowlers", self.show_bowling),
            ("Top Fielders", self.show_fielding),
            ("Points Table", self.show_teams),
            ("Visualize Batsmen", self.viz_batsmen),
            ("Visualize Bowling", self.viz_bowling),
            ("Team Analysis", self.viz_team),
            ("Generate Report", self.gen_report),
            ("Search Player", self.do_search),
            ("Filter by Team", self.do_team_filter),
            ("Dataset Info", self.do_dataset_info),
            ("Min Matches Filter", self.do_min_matches),
            ("Column Descriptions", self.do_column_desc),
            ("Clear Screen", self.do_clear_screen),
            ("Exit", self.root.quit),
        ]

        for i, (text, cmd) in enumerate(buttons):
            r, c = divmod(i, 5)
            tk.Button(btn_frame, text=text, command=cmd,
                      width=18, bg="#4a90e2", fg="white",
                      font=("Arial", 10, "bold")).grid(row=r, column=c, padx=6, pady=6)

        # Compare players section
        cmp_frame = tk.LabelFrame(self.root, text="Compare Two Players",
                                  padx=10, pady=10, font=("Arial", 11, "bold"))
        cmp_frame.pack(pady=10, fill=tk.X, padx=20)

        tk.Label(cmp_frame, text="Player 1:").grid(row=0, column=0, padx=5)
        self.p1_entry = tk.Entry(cmp_frame, width=20)
        self.p1_entry.grid(row=0, column=1, padx=5)

        tk.Label(cmp_frame, text="Player 2:").grid(row=0, column=2, padx=5)
        self.p2_entry = tk.Entry(cmp_frame, width=20)
        self.p2_entry.grid(row=0, column=3, padx=5)

        tk.Label(cmp_frame, text="Category:").grid(row=0, column=4, padx=5)
        self.cat_var = tk.StringVar(value="batting")
        cat_combo = ttk.Combobox(cmp_frame, textvariable=self.cat_var,
                                 values=["batting", "bowling"], width=12, state="readonly")
        cat_combo.grid(row=0, column=5, padx=5)

        tk.Button(cmp_frame, text="Compare", command=self.do_compare,
                  bg="#2ecc71", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=6, padx=10)

        # Output text area
        out_frame = tk.Frame(self.root)
        out_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

        self.text = tk.Text(out_frame, wrap=tk.WORD, font=("Consolas", 11),
                            bg="#f8f9fa", fg="#222")
        scroll = tk.Scrollbar(out_frame, command=self.text.yview)
        self.text.configure(yscrollcommand=scroll.set)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Status bar
        self.status = tk.Label(self.root, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status.pack(fill=tk.X)

        # Welcome message
        self.append_text("🏏 Welcome to IPL 2026 Statistics Analyzer (GUI)\n")
        self.append_text("=" * 50 + "\n")
        self.append_text("Click a button above to begin analysis.\n\n")

    def append_text(self, text):
        self.text.insert(tk.END, text)
        self.text.see(tk.END)

    def clear_text(self):
        self.text.delete("1.0", tk.END)

    def run_and_capture(self, func, label):
        """Run a function that prints to stdout, capture and display it in the text area."""
        self.clear_text()
        self.status.config(text=f"Running: {label}...")
        buf = io.StringIO()
        with redirect_stdout(buf):
            func()
        output = buf.getvalue()
        self.append_text(output)
        self.status.config(text="Ready")

    def show_summary(self):
        self.run_and_capture(self.analyzer.display_summary, "Tournament Summary")

    def show_batting(self):
        self.run_and_capture(lambda: self.analyzer.top_performers('batting', 10), "Top Batsmen")

    def show_bowling(self):
        self.run_and_capture(lambda: self.analyzer.top_performers('bowling', 10), "Top Bowlers")

    def show_fielding(self):
        self.run_and_capture(lambda: self.analyzer.top_performers('fielding', 10), "Top Fielders")

    def show_teams(self):
        self.run_and_capture(lambda: self.analyzer.top_performers('team', 10), "Points Table")

    def viz_batsmen(self):
        self.status.config(text="Opening batsmen chart...")
        self.analyzer.visualize_top_batsmen(10)
        self.status.config(text="Ready")

    def viz_bowling(self):
        self.status.config(text="Opening bowling chart...")
        self.analyzer.visualize_bowling_analysis(10)
        self.status.config(text="Ready")

    def viz_team(self):
        self.status.config(text="Opening team analysis chart...")
        self.analyzer.team_analysis()
        self.status.config(text="Ready")

    def gen_report(self):
        self.clear_text()
        self.status.config(text="Generating report...")
        self.analyzer.generate_report()
        self.append_text("✅ Report generated: ipl_2026_analysis_report.txt\n")
        self.status.config(text="Ready")

    def do_compare(self):
        p1 = self.p1_entry.get().strip()
        p2 = self.p2_entry.get().strip()
        cat = self.cat_var.get()
        if not p1 or not p2:
            messagebox.showwarning("Input needed", "Please enter both player names.")
            return
        self.clear_text()
        self.status.config(text=f"Comparing {p1} vs {p2}...")
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.analyzer.compare_players(p1, p2, cat)
        output = buf.getvalue()
        if not output.strip():
            output = f"No data found for {p1} or {p2} in the {cat} category.\n"
        self.append_text(output)
        self.status.config(text="Ready")

    def do_search(self):
        name = simpledialog.askstring("Search Player", "Enter player name to search:")
        if not name:
            return
        self.clear_text()
        self.status.config(text=f"Searching for {name}...")
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.analyzer.search_player(name)
        output = buf.getvalue()
        if not output.strip():
            output = f"No data found for '{name}'.\n"
        self.append_text(output)
        self.status.config(text="Ready")

    def do_team_filter(self):
        cat = simpledialog.askstring("Filter by Team", "Category (batting/bowling/fielding):")
        if not cat or cat.lower() not in ('batting', 'bowling', 'fielding'):
            messagebox.showwarning("Invalid", "Category must be batting, bowling, or fielding.")
            return
        team = simpledialog.askstring("Filter by Team", "Enter team name:")
        if not team:
            return
        self.clear_text()
        self.status.config(text=f"Filtering {team} in {cat}...")
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.analyzer.filter_by_team(team, cat)
        output = buf.getvalue()
        if not output.strip():
            output = f"No data found for team '{team}' in {cat}.\n"
        self.append_text(output)
        self.status.config(text="Ready")

    def do_dataset_info(self):
        self.clear_text()
        self.status.config(text="Loading dataset info...")
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.analyzer.display_dataset_info()
        output = buf.getvalue()
        self.append_text(output)
        self.status.config(text="Ready")

    def do_min_matches(self):
        cat = simpledialog.askstring("Min Matches Filter", "Category (batting/bowling/fielding):")
        if not cat or cat.lower() not in ('batting', 'bowling', 'fielding'):
            messagebox.showwarning("Invalid", "Category must be batting, bowling, or fielding.")
            return
        try:
            min_matches = simpledialog.askinteger("Min Matches Filter", "Enter minimum matches:", minvalue=0)
            if min_matches is None:
                return
        except (ValueError, TypeError):
            messagebox.showwarning("Invalid", "Please enter a valid number.")
            return
        self.clear_text()
        self.status.config(text=f"Filtering matches ≥ {min_matches} in {cat}...")
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.analyzer.filter_by_min_matches(cat, min_matches)
        output = buf.getvalue()
        if not output.strip():
            output = f"No data found with matches ≥ {min_matches} in {cat}.\n"
        self.append_text(output)
        self.status.config(text="Ready")

    def do_column_desc(self):
        self.clear_text()
        self.status.config(text="Loading column descriptions...")
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.analyzer.show_column_descriptions()
        output = buf.getvalue()
        self.append_text(output)
        self.status.config(text="Ready")

    def do_clear_screen(self):
        self.clear_text()
        self.append_text("🏏 IPL 2026 Statistics Analyzer - Screen Cleared\n\n")
        self.status.config(text="Screen cleared")


def main():
    root = tk.Tk()
    app = IPLGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()