#!/usr/bin/env python3
"""
Banking Project Dashboard
Displays key metrics from banking colleague interviews and project outcomes.
"""

import tkinter as tk
from tkinter import ttk
import matplotlib
matplotlib.use('TkAgg')  # Set backend before importing pyplot
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np

class BankingDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Banking Project Dashboard")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f5f5f5')
        
        # Project data
        self.data = {
            'interviews': 10,
            'current_rating': 'Bronze',
            'future_rating': 'Platinum',
            'friction_reduction': 50,
            'taps_before': 50,
            'taps_after': 34,
            'swivels_before': 18,
            'swivels_after': 3,
            'nps_rating': 100,
            'new_features': 20,
            'delivery_met': True
        }
        
        self.setup_ui()
    
    def setup_ui(self):
        # Main title
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        title_frame.pack(fill='x', pady=(0, 20))
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(title_frame, text="Banking Project Dashboard", 
                              font=('Arial', 24, 'bold'), fg='white', bg='#2c3e50')
        title_label.pack(expand=True)
        
        # Create main container
        main_frame = tk.Frame(self.root, bg='#f5f5f5')
        main_frame.pack(fill='both', expand=True, padx=20)
        
        # Top metrics row
        top_frame = tk.Frame(main_frame, bg='#f5f5f5')
        top_frame.pack(fill='x', pady=(0, 20))
        
        self.create_metric_card(top_frame, "Interviews Conducted", 
                               str(self.data['interviews']), "#3498db", 0, 0)
        self.create_metric_card(top_frame, "Current Rating", 
                               self.data['current_rating'], "#e74c3c", 0, 1)
        self.create_metric_card(top_frame, "Future Rating", 
                               self.data['future_rating'], "#f39c12", 0, 2)
        self.create_metric_card(top_frame, "NPS Rating", 
                               f"{self.data['nps_rating']}%", "#27ae60", 0, 3)
        
        # Charts frame
        charts_frame = tk.Frame(main_frame, bg='#f5f5f5')
        charts_frame.pack(fill='both', expand=True)
        
        # Left charts
        left_frame = tk.Frame(charts_frame, bg='#f5f5f5')
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        self.create_friction_chart(left_frame)
        
        # Right charts
        right_frame = tk.Frame(charts_frame, bg='#f5f5f5')
        right_frame.pack(side='right', fill='both', expand=True, padx=(10, 0))
        
        self.create_interaction_chart(right_frame)
        
        # Bottom metrics
        bottom_frame = tk.Frame(main_frame, bg='#f5f5f5')
        bottom_frame.pack(fill='x', pady=(20, 0))
        
        self.create_metric_card(bottom_frame, "New Features Delivered", 
                               str(self.data['new_features']), "#9b59b6", 0, 0)
        self.create_metric_card(bottom_frame, "Delivery Target", 
                               "Met" if self.data['delivery_met'] else "Missed", 
                               "#27ae60" if self.data['delivery_met'] else "#e74c3c", 0, 1)
        self.create_metric_card(bottom_frame, "Friction Reduction", 
                               f"{self.data['friction_reduction']}%", "#1abc9c", 0, 2)
        
        # Add quit button
        quit_button = tk.Button(bottom_frame, text="Quit", command=self.root.quit,
                               bg="#e74c3c", fg="white", font=('Arial', 12, 'bold'))
        quit_button.grid(row=0, column=3, padx=10, pady=10)
    
    def create_metric_card(self, parent, title, value, color, row, col):
        card_frame = tk.Frame(parent, bg='white', relief='raised', bd=2)
        card_frame.grid(row=row, column=col, padx=10, pady=10, sticky='ew')
        parent.grid_columnconfigure(col, weight=1)
        
        # Title
        title_label = tk.Label(card_frame, text=title, font=('Arial', 12, 'bold'), 
                              bg='white', fg='#34495e')
        title_label.pack(pady=(15, 5))
        
        # Value
        value_label = tk.Label(card_frame, text=value, font=('Arial', 20, 'bold'), 
                              bg='white', fg=color)
        value_label.pack(pady=(0, 15))
    
    def create_friction_chart(self, parent):
        chart_frame = tk.Frame(parent, bg='white', relief='raised', bd=2)
        chart_frame.pack(fill='both', expand=True, pady=(0, 10))
        
        title_label = tk.Label(chart_frame, text="User Interaction Metrics", 
                              font=('Arial', 14, 'bold'), bg='white', fg='#34495e')
        title_label.pack(pady=(10, 5))
        
        fig = Figure(figsize=(6, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        metrics = ['Taps', 'Swivels']
        before = [self.data['taps_before'], self.data['swivels_before']]
        after = [self.data['taps_after'], self.data['swivels_after']]
        
        x = np.arange(len(metrics))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, before, width, label='Before', color='#e74c3c', alpha=0.8)
        bars2 = ax.bar(x + width/2, after, width, label='After', color='#27ae60', alpha=0.8)
        
        ax.set_ylabel('Count')
        ax.set_title('Before vs After Comparison')
        ax.set_xticks(x)
        ax.set_xticklabels(metrics)
        ax.legend()
        
        # Add value labels on bars
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                       f'{int(height)}', ha='center', va='bottom')
        
        fig.patch.set_facecolor('white')
        ax.set_facecolor('white')
        
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True, padx=10, pady=10)
    
    def create_interaction_chart(self, parent):
        chart_frame = tk.Frame(parent, bg='white', relief='raised', bd=2)
        chart_frame.pack(fill='both', expand=True, pady=(0, 10))
        
        title_label = tk.Label(chart_frame, text="Rating Progression", 
                              font=('Arial', 14, 'bold'), bg='white', fg='#34495e')
        title_label.pack(pady=(10, 5))
        
        fig = Figure(figsize=(6, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        ratings = ['Bronze', 'Platinum']
        values = [1, 4]  # Bronze=1, Platinum=4 for visualization
        colors = ['#cd7f32', '#e5e4e2']  # Bronze and Platinum colors
        
        bars = ax.bar(ratings, values, color=colors, alpha=0.8, edgecolor='black', linewidth=2)
        
        ax.set_ylabel('Rating Level')
        ax.set_title('Current State → Future State (MVP)')
        ax.set_ylim(0, 5)
        
        # Add value labels
        rating_names = ['Bronze', 'Platinum']
        for i, (bar, name) in enumerate(zip(bars, rating_names)):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                   name, ha='center', va='bottom', fontweight='bold')
        
        fig.patch.set_facecolor('white')
        ax.set_facecolor('white')
        
        canvas = FigureCanvasTkAgg(fig, chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True, padx=10, pady=10)

def main():
    try:
        print("Creating tkinter root window...")
        root = tk.Tk()
        print("Creating BankingDashboard...")
        app = BankingDashboard(root)
        print("Starting mainloop...")
        root.mainloop()
        print("Mainloop ended")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()