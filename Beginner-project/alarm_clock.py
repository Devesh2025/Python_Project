#!/usr/bin/env python3
"""
Alarm Clock
Set alarms and receive notifications at specified times
"""

import time
from datetime import datetime, timedelta
import threading
import os
import sys

class Alarm:
    def __init__(self, alarm_time, label="Alarm", enabled=True):
        self.alarm_time = alarm_time
        self.label = label
        self.enabled = enabled
        self.triggered = False
    
    def __str__(self):
        status = "ON" if self.enabled else "OFF"
        return f"{self.alarm_time.strftime('%I:%M %p')} - {self.label} [{status}]"

class AlarmClock:
    def __init__(self):
        self.alarms = []
        self.running = True
        self.check_thread = None
    
    def add_alarm(self, alarm_time, label="Alarm"):
        """Add a new alarm"""
        alarm = Alarm(alarm_time, label)
        self.alarms.append(alarm)
        self.alarms.sort(key=lambda x: x.alarm_time)
        return alarm
    
    def remove_alarm(self, index):
        """Remove an alarm by index"""
        if 0 <= index < len(self.alarms):
            removed = self.alarms.pop(index)
            return removed
        return None
    
    def toggle_alarm(self, index):
        """Enable/disable an alarm"""
        if 0 <= index < len(self.alarms):
            self.alarms[index].enabled = not self.alarms[index].enabled
            return True
        return False
    
    def check_alarms(self):
        """Continuously check for alarms"""
        while self.running:
            now = datetime.now()
            
            for alarm in self.alarms:
                if alarm.enabled and not alarm.triggered:
                    # Check if it's time for the alarm
                    time_diff = (alarm.alarm_time - now).total_seconds()
                    
                    if -10 <= time_diff <= 0:  # Trigger within 10 second window
                        alarm.triggered = True
                        self.trigger_alarm(alarm)
            
            time.sleep(1)
    
    def trigger_alarm(self, alarm):
        """Trigger an alarm"""
        print("\n" + "=" * 60)
        print("🔔 " + "ALARM! " * 8 + "🔔")
        print("=" * 60)
        print(f"Time: {alarm.alarm_time.strftime('%I:%M %p')}")
        print(f"Label: {alarm.label}")
        print("=" * 60)
        
        # Beep sound (may not work on all systems)
        for _ in range(5):
            print('\a', end='', flush=True)
            time.sleep(0.5)
        
        print("\nPress Enter to stop the alarm...")
    
    def start_monitoring(self):
        """Start alarm monitoring in background thread"""
        self.check_thread = threading.Thread(target=self.check_alarms, daemon=True)
        self.check_thread.start()
    
    def stop_monitoring(self):
        """Stop alarm monitoring"""
        self.running = False

def parse_time_input(time_str):
    """Parse time input in various formats"""
    time_str = time_str.strip().lower()
    
    try:
        # Try HH:MM format
        if ':' in time_str:
            # Check for AM/PM
            if 'am' in time_str or 'pm' in time_str:
                time_str = time_str.replace('am', ' AM').replace('pm', ' PM')
                alarm_time = datetime.strptime(time_str.strip(), '%I:%M %p')
            else:
                alarm_time = datetime.strptime(time_str, '%H:%M')
            
            # Set to today or tomorrow
            now = datetime.now()
            alarm_time = alarm_time.replace(year=now.year, month=now.month, day=now.day)
            
            # If time has passed today, set for tomorrow
            if alarm_time <= now:
                alarm_time += timedelta(days=1)
            
            return alarm_time
    except:
        pass
    
    return None

def display_alarms(alarm_clock):
    """Display all alarms"""
    if not alarm_clock.alarms:
        print("\nNo alarms set.")
        return
    
    print("\n" + "=" * 60)
    print("                    YOUR ALARMS")
    print("=" * 60)
    
    now = datetime.now()
    
    for i, alarm in enumerate(alarm_clock.alarms):
        status = "✓" if alarm.enabled else "✗"
        time_str = alarm.alarm_time.strftime('%I:%M %p')
        
        # Calculate time until alarm
        if alarm.enabled and not alarm.triggered:
            time_diff = alarm.alarm_time - now
            hours, remainder = divmod(int(time_diff.total_seconds()), 3600)
            minutes = remainder // 60
            
            if hours > 0:
                time_until = f"in {hours}h {minutes}m"
            else:
                time_until = f"in {minutes}m"
        else:
            time_until = "Disabled" if not alarm.enabled else "Triggered"
        
        print(f"{i+1}. {status} {time_str} - {alarm.label:<20} ({time_until})")
    
    print("=" * 60)

def display_quick_alarms():
    """Display quick alarm options"""
    print("\n" + "=" * 60)
    print("Quick Alarms:")
    now = datetime.now()
    
    for minutes in [5, 10, 15, 30, 60]:
        alarm_time = now + timedelta(minutes=minutes)
        print(f"  {minutes} min  - {alarm_time.strftime('%I:%M %p')}")
    
    print("=" * 60)

def main():
    alarm_clock = AlarmClock()
    alarm_clock.start_monitoring()
    
    print("=" * 60)
    print("                 ALARM CLOCK")
    print("=" * 60)
    print(f"Current time: {datetime.now().strftime('%I:%M %p')}")
    
    try:
        while True:
            print("\n" + "=" * 60)
            print("Options:")
            print("1. Add alarm")
            print("2. View alarms")
            print("3. Enable/Disable alarm")
            print("4. Delete alarm")
            print("5. Quick alarm")
            print("6. Current time")
            print("7. Exit")
            print("=" * 60)
            
            choice = input("\nEnter your choice (1-7): ")
            
            if choice == '1':
                # Add alarm
                print("\nEnter alarm time:")
                print("  Format: HH:MM (24-hour) or HH:MM AM/PM")
                print("  Examples: 14:30, 2:30 PM, 07:00, 7:00 AM")
                
                time_input = input("Time: ")
                alarm_time = parse_time_input(time_input)
                
                if alarm_time:
                    label = input("Alarm label (optional): ") or "Alarm"
                    alarm_clock.add_alarm(alarm_time, label)
                    print(f"\n✓ Alarm set for {alarm_time.strftime('%I:%M %p')}")
                else:
                    print("\nInvalid time format!")
            
            elif choice == '2':
                # View alarms
                display_alarms(alarm_clock)
            
            elif choice == '3':
                # Toggle alarm
                display_alarms(alarm_clock)
                if alarm_clock.alarms:
                    try:
                        index = int(input("\nEnter alarm number to toggle: ")) - 1
                        if alarm_clock.toggle_alarm(index):
                            status = "enabled" if alarm_clock.alarms[index].enabled else "disabled"
                            print(f"\n✓ Alarm {status}")
                        else:
                            print("\nInvalid alarm number!")
                    except ValueError:
                        print("\nPlease enter a valid number!")
            
            elif choice == '4':
                # Delete alarm
                display_alarms(alarm_clock)
                if alarm_clock.alarms:
                    try:
                        index = int(input("\nEnter alarm number to delete: ")) - 1
                        removed = alarm_clock.remove_alarm(index)
                        if removed:
                            print(f"\n✓ Alarm deleted: {removed}")
                        else:
                            print("\nInvalid alarm number!")
                    except ValueError:
                        print("\nPlease enter a valid number!")
            
            elif choice == '5':
                # Quick alarm
                display_quick_alarms()
                try:
                    minutes = int(input("\nMinutes from now: "))
                    if minutes > 0:
                        alarm_time = datetime.now() + timedelta(minutes=minutes)
                        label = input("Alarm label (optional): ") or f"{minutes} min alarm"
                        alarm_clock.add_alarm(alarm_time, label)
                        print(f"\n✓ Alarm set for {alarm_time.strftime('%I:%M %p')}")
                    else:
                        print("\nMinutes must be positive!")
                except ValueError:
                    print("\nPlease enter a valid number!")
            
            elif choice == '6':
                # Show current time
                now = datetime.now()
                print("\n" + "=" * 60)
                print(f"Current Time: {now.strftime('%I:%M:%S %p')}")
                print(f"Date: {now.strftime('%A, %B %d, %Y')}")
                print("=" * 60)
            
            elif choice == '7':
                alarm_clock.stop_monitoring()
                print("\nGoodbye! 🕐")
                break
            
            else:
                print("Invalid choice. Please select 1-7.")
    
    except KeyboardInterrupt:
        alarm_clock.stop_monitoring()
        print("\n\nAlarm clock stopped.")

if __name__ == "__main__":
    main()
