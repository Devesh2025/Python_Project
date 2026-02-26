#!/usr/bin/env python3
"""
Digital Clock
Display current time in a GUI window with customizable formats
"""

import tkinter as tk
from datetime import datetime
import time

class DigitalClock:
    def __init__(self, root):
        self.root = root
        self.root.title("Digital Clock")
        self.root.geometry("500x200")
        self.root.resizable(False, False)
        self.root.configure(bg='black')
        
        # Time format
        self.format_24h = True
        
        # Title label
        self.title_label = tk.Label(
            root,
            text="DIGITAL CLOCK",
            font=("Arial", 16, "bold"),
            bg='black',
            fg='cyan'
        )
        self.title_label.pack(pady=10)
        
        # Time label
        self.time_label = tk.Label(
            root,
            font=("Digital-7", 60, "bold"),
            bg='black',
            fg='#00ff00'
        )
        self.time_label.pack(pady=10)
        
        # Date label
        self.date_label = tk.Label(
            root,
            font=("Arial", 14),
            bg='black',
            fg='white'
        )
        self.date_label.pack()
        
        # Format button
        self.format_button = tk.Button(
            root,
            text="Switch to 12-hour",
            command=self.toggle_format,
            bg='#333333',
            fg='white',
            font=("Arial", 10),
            relief=tk.FLAT,
            cursor='hand2'
        )
        self.format_button.pack(pady=10)
        
        # Update clock
        self.update_time()
    
    def toggle_format(self):
        """Toggle between 12-hour and 24-hour format"""
        self.format_24h = not self.format_24h
        if self.format_24h:
            self.format_button.config(text="Switch to 12-hour")
        else:
            self.format_button.config(text="Switch to 24-hour")
    
    def update_time(self):
        """Update the clock display"""
        now = datetime.now()
        
        # Format time
        if self.format_24h:
            time_string = now.strftime("%H:%M:%S")
        else:
            time_string = now.strftime("%I:%M:%S %p")
        
        # Format date
        date_string = now.strftime("%A, %B %d, %Y")
        
        # Update labels
        self.time_label.config(text=time_string)
        self.date_label.config(text=date_string)
        
        # Schedule next update
        self.root.after(1000, self.update_time)

def main():
    root = tk.Tk()
    clock = DigitalClock(root)
    root.mainloop()

if __name__ == "__main__":
    main()
