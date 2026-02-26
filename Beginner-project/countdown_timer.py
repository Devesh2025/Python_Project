#!/usr/bin/env python3
"""
Countdown Timer
Set and run countdown timers with visual display
"""

import time
import sys
from datetime import datetime, timedelta

def clear_line():
    """Clear the current line in terminal"""
    sys.stdout.write('\r')
    sys.stdout.write('\033[K')
    sys.stdout.flush()

def format_time(seconds):
    """Format seconds into HH:MM:SS"""
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"

def countdown(seconds, message="Timer"):
    """Run a countdown timer"""
    total_seconds = seconds
    
    print(f"\n{message} - Duration: {format_time(seconds)}")
    print("=" * 50)
    print("\nPress Ctrl+C to stop the timer\n")
    
    try:
        while seconds > 0:
            # Calculate progress bar
            progress = (total_seconds - seconds) / total_seconds
            bar_length = 30
            filled = int(bar_length * progress)
            bar = "█" * filled + "░" * (bar_length - filled)
            
            # Display countdown
            time_str = format_time(seconds)
            percentage = int(progress * 100)
            
            sys.stdout.write(f'\r⏱  {time_str} [{bar}] {percentage}%')
            sys.stdout.flush()
            
            time.sleep(1)
            seconds -= 1
        
        # Timer complete
        sys.stdout.write(f'\r✓ COMPLETE! [{bar}] 100%\n')
        sys.stdout.flush()
        print(f"\n🔔 {message} finished!")
        
        # Beep alert (may not work on all systems)
        for _ in range(3):
            print('\a', end='', flush=True)
            time.sleep(0.3)
    
    except KeyboardInterrupt:
        print("\n\n⏸  Timer stopped by user")

def parse_time_input(time_str):
    """Parse time input in various formats"""
    time_str = time_str.strip().lower()
    
    # Format: HH:MM:SS
    if ':' in time_str:
        parts = time_str.split(':')
        try:
            if len(parts) == 2:
                minutes, seconds = map(int, parts)
                return minutes * 60 + seconds
            elif len(parts) == 3:
                hours, minutes, seconds = map(int, parts)
                return hours * 3600 + minutes * 60 + seconds
        except ValueError:
            return None
    
    # Format: number + unit (e.g., "5m", "30s", "2h")
    elif time_str[-1] in ['s', 'm', 'h']:
        try:
            value = int(time_str[:-1])
            unit = time_str[-1]
            if unit == 's':
                return value
            elif unit == 'm':
                return value * 60
            elif unit == 'h':
                return value * 3600
        except ValueError:
            return None
    
    # Just a number (assume seconds)
    else:
        try:
            return int(time_str)
        except ValueError:
            return None
    
    return None

def main():
    print("=" * 50)
    print("             COUNTDOWN TIMER")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. Set custom timer")
        print("2. Quick timers")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ")
        
        if choice == '1':
            print("\nEnter duration:")
            print("  Examples: '5m', '90s', '1h', '1:30', '0:05:00'")
            time_input = input("Duration: ")
            
            seconds = parse_time_input(time_input)
            if seconds and seconds > 0:
                message = input("Timer name (optional): ") or "Countdown"
                countdown(seconds, message)
            else:
                print("Invalid time format. Please try again.")
        
        elif choice == '2':
            print("\nQuick Timers:")
            print("1. Pomodoro (25 minutes)")
            print("2. Short break (5 minutes)")
            print("3. Long break (15 minutes)")
            print("4. 1 minute")
            print("5. 10 seconds (test)")
            
            quick = input("\nSelect timer (1-5): ")
            
            quick_timers = {
                '1': (25 * 60, "Pomodoro"),
                '2': (5 * 60, "Short Break"),
                '3': (15 * 60, "Long Break"),
                '4': (60, "1 Minute"),
                '5': (10, "10 Second Test")
            }
            
            if quick in quick_timers:
                seconds, message = quick_timers[quick]
                countdown(seconds, message)
            else:
                print("Invalid selection")
        
        elif choice == '3':
            print("\nGoodbye!")
            break
        
        else:
            print("Invalid choice. Please select 1-3.")

if __name__ == "__main__":
    main()
