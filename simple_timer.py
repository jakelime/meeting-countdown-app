#!/usr/bin/env python3
"""
Simple Command Line Meeting Countdown
A lightweight command-line version of the meeting countdown app.
"""

import time
from datetime import datetime, timedelta
import sys
import os
import json
try:
    from plyer import notification
except ImportError:
    notification = None

class SimpleMeetingTimer:
    def __init__(self):
        self.meetings_file = "simple_meetings.json"
        self.meetings = self.load_meetings()
        
    def load_meetings(self):
        """Load meetings from JSON file"""
        try:
            if os.path.exists(self.meetings_file):
                with open(self.meetings_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error loading meetings: {e}")
        return []
        
    def save_meetings(self):
        """Save meetings to JSON file"""
        try:
            with open(self.meetings_file, 'w') as f:
                json.dump(self.meetings, f, indent=2)
        except Exception as e:
            print(f"Error saving meetings: {e}")
            
    def add_meeting(self, name, meeting_time, alert_minutes=5):
        """Add a new meeting"""
        meeting = {
            'name': name,
            'datetime': meeting_time.isoformat(),
            'alert_minutes': alert_minutes,
            'alerted': False
        }
        self.meetings.append(meeting)
        self.save_meetings()
        print(f"✅ Meeting '{name}' scheduled for {meeting_time.strftime('%Y-%m-%d %H:%M')}")
        
    def list_meetings(self):
        """List all upcoming meetings"""
        now = datetime.now()
        upcoming = []
        
        for meeting in self.meetings:
            meeting_dt = datetime.fromisoformat(meeting['datetime'])
            if meeting_dt > now:
                upcoming.append((meeting, meeting_dt))
                
        if not upcoming:
            print("📅 No upcoming meetings scheduled.")
            return
            
        print("\n📅 Upcoming Meetings:")
        print("-" * 60)
        for meeting, meeting_dt in sorted(upcoming, key=lambda x: x[1]):
            time_diff = meeting_dt - now
            days = time_diff.days
            hours, remainder = divmod(time_diff.seconds, 3600)
            minutes, _ = divmod(remainder, 60)
            
            if days > 0:
                countdown = f"{days} days, {hours} hours, {minutes} minutes"
            elif hours > 0:
                countdown = f"{hours} hours, {minutes} minutes"
            else:
                countdown = f"{minutes} minutes"
                
            print(f"📝 {meeting['name']}")
            print(f"   🕐 {meeting_dt.strftime('%Y-%m-%d %H:%M')}")
            print(f"   ⏱️  Time remaining: {countdown}")
            print(f"   🔔 Alert: {meeting['alert_minutes']} minutes before")
            print()
            
    def start_monitoring(self):
        """Start monitoring meetings for alerts"""
        print("🔍 Starting meeting monitor...")
        print("Press Ctrl+C to stop")
        
        try:
            while True:
                now = datetime.now()
                
                for meeting in self.meetings[:]:  # Copy to avoid modification during iteration
                    meeting_dt = datetime.fromisoformat(meeting['datetime'])
                    
                    # Remove past meetings
                    if meeting_dt < now:
                        self.meetings.remove(meeting)
                        continue
                        
                    # Check for alerts
                    alert_time = meeting_dt - timedelta(minutes=meeting['alert_minutes'])
                    if now >= alert_time and not meeting['alerted']:
                        self.send_alert(meeting, meeting_dt)
                        meeting['alerted'] = True
                        self.save_meetings()
                        
                time.sleep(30)  # Check every 30 seconds
                
        except KeyboardInterrupt:
            print("\n👋 Meeting monitor stopped.")
            self.save_meetings()
            
    def send_alert(self, meeting, meeting_dt):
        """Send meeting alert"""
        print("\n🚨 MEETING ALERT! 🚨")
        print(f"📝 Meeting: {meeting['name']}")
        print(f"🕐 Time: {meeting_dt.strftime('%H:%M')}")
        print(f"⏰ Starting in {meeting['alert_minutes']} minutes!")
        print("-" * 40)
        
        # Try to send desktop notification
        if notification:
            try:
                notification.notify(
                    title="Meeting Alert!",
                    message=f"Meeting '{meeting['name']}' starts at {meeting_dt.strftime('%H:%M')}",
                    app_name="Meeting Timer",
                    timeout=10
                )
            except Exception as e:
                print(f"Could not send desktop notification: {e}")
        else:
            print("Desktop notifications not available (install plyer package)")
            
        # System beep (Windows)
        try:
            import winsound
            winsound.Beep(800, 1000)  # 800 Hz for 1 second
        except ImportError:
            # For non-Windows systems
            print("\a")  # Terminal bell
            
    def clear_meetings(self):
        """Clear all meetings"""
        self.meetings.clear()
        self.save_meetings()
        print("🗑️ All meetings cleared.")

def parse_time_input(time_str):
    """Parse various time input formats"""
    now = datetime.now()
    
    # Try different formats
    formats = [
        "%H:%M",  # 14:30
        "%I:%M %p",  # 2:30 PM
        "%I %p",  # 2 PM
        "%H",  # 14
    ]
    
    for fmt in formats:
        try:
            time_obj = datetime.strptime(time_str, fmt).time()
            # Combine with today's date
            meeting_dt = datetime.combine(now.date(), time_obj)
            
            # If time has passed today, schedule for tomorrow
            if meeting_dt <= now:
                meeting_dt += timedelta(days=1)
                
            return meeting_dt
        except ValueError:
            continue
            
    # Try relative time (e.g., "in 30 minutes", "in 2 hours")
    if time_str.lower().startswith("in "):
        parts = time_str.lower().split()
        if len(parts) >= 3:
            try:
                amount = int(parts[1])
                unit = parts[2]
                
                if unit.startswith("minute"):
                    return now + timedelta(minutes=amount)
                elif unit.startswith("hour"):
                    return now + timedelta(hours=amount)
                elif unit.startswith("day"):
                    return now + timedelta(days=amount)
            except ValueError:
                pass
                
    raise ValueError(f"Could not parse time: {time_str}")

def main():
    """Main CLI function"""
    timer = SimpleMeetingTimer()
    
    if len(sys.argv) == 1:
        print("📅 Simple Meeting Countdown Timer")
        print("=" * 40)
        print("Commands:")
        print("  python simple_timer.py add <name> <time> [alert_minutes]")
        print("  python simple_timer.py list")
        print("  python simple_timer.py monitor")
        print("  python simple_timer.py clear")
        print("\nTime formats:")
        print("  14:30, 2:30 PM, 2 PM, 14")
        print("  'in 30 minutes', 'in 2 hours'")
        print("\nExamples:")
        print("  python simple_timer.py add 'Team Meeting' 14:30 10")
        print("  python simple_timer.py add 'Lunch Break' '12:00 PM'")
        print("  python simple_timer.py add 'Call with Client' 'in 2 hours' 15")
        return
        
    command = sys.argv[1].lower()
    
    if command == "add":
        if len(sys.argv) < 4:
            print("❌ Usage: python simple_timer.py add <name> <time> [alert_minutes]")
            return
            
        name = sys.argv[2]
        time_str = sys.argv[3]
        alert_minutes = int(sys.argv[4]) if len(sys.argv) > 4 else 5
        
        try:
            meeting_time = parse_time_input(time_str)
            timer.add_meeting(name, meeting_time, alert_minutes)
        except ValueError as e:
            print(f"❌ Error: {e}")
            
    elif command == "list":
        timer.list_meetings()
        
    elif command == "monitor":
        timer.start_monitoring()
        
    elif command == "clear":
        timer.clear_meetings()
        
    else:
        print(f"❌ Unknown command: {command}")

if __name__ == "__main__":
    main()
