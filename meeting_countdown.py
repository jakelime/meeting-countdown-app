#!/usr/bin/env python3
"""
Meeting Countdown Application
A Python application with GUI that allows you to schedule meetings
and get countdown timers with alerts.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta
import threading
import time
import json
import os
from plyer import notification
import pygame

class MeetingCountdownApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Meeting Countdown Timer")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize pygame mixer for sound alerts
        pygame.mixer.init()
        
        # Data storage
        self.meetings = []
        self.data_file = "meetings.json"
        self.load_meetings()
        
        # Running timers
        self.running_timers = {}
        
        self.setup_ui()
        self.update_meeting_list()
        self.start_timer_thread()
        
    def setup_ui(self):
        """Setup the user interface"""
        # Title
        title_label = tk.Label(
            self.root, 
            text="Meeting Countdown Timer", 
            font=("Arial", 18, "bold"),
            bg='#f0f0f0',
            fg='#333'
        )
        title_label.pack(pady=10)
        
        # Add meeting frame
        add_frame = tk.LabelFrame(
            self.root, 
            text="Add New Meeting", 
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            padx=10,
            pady=10
        )
        add_frame.pack(fill='x', padx=20, pady=10)
        
        # Meeting name
        tk.Label(add_frame, text="Meeting Name:", bg='#f0f0f0').grid(row=0, column=0, sticky='w', padx=5, pady=5)
        self.name_entry = tk.Entry(add_frame, width=30, font=("Arial", 10))
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)
        
        # Date
        tk.Label(add_frame, text="Date (YYYY-MM-DD):", bg='#f0f0f0').grid(row=0, column=2, sticky='w', padx=5, pady=5)
        self.date_entry = tk.Entry(add_frame, width=15, font=("Arial", 10))
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.date_entry.grid(row=0, column=3, padx=5, pady=5)
        
        # Time
        tk.Label(add_frame, text="Time (HH:MM):", bg='#f0f0f0').grid(row=1, column=0, sticky='w', padx=5, pady=5)
        self.time_entry = tk.Entry(add_frame, width=10, font=("Arial", 10))
        self.time_entry.grid(row=1, column=1, padx=5, pady=5)
        
        # Alert minutes before
        tk.Label(add_frame, text="Alert (minutes before):", bg='#f0f0f0').grid(row=1, column=2, sticky='w', padx=5, pady=5)
        self.alert_entry = tk.Entry(add_frame, width=10, font=("Arial", 10))
        self.alert_entry.insert(0, "5")
        self.alert_entry.grid(row=1, column=3, padx=5, pady=5)
        
        # Buttons
        button_frame = tk.Frame(add_frame, bg='#f0f0f0')
        button_frame.grid(row=2, column=0, columnspan=4, pady=10)
        
        add_btn = tk.Button(
            button_frame, 
            text="Add Meeting", 
            command=self.add_meeting,
            bg='#4CAF50',
            fg='white',
            font=("Arial", 10, "bold"),
            padx=20
        )
        add_btn.pack(side='left', padx=5)
        
        # Meetings list frame
        list_frame = tk.LabelFrame(
            self.root, 
            text="Scheduled Meetings", 
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            padx=10,
            pady=10
        )
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Treeview for meetings
        columns = ('Name', 'Date', 'Time', 'Countdown', 'Status')
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=10)
        
        # Configure columns
        self.tree.heading('Name', text='Meeting Name')
        self.tree.heading('Date', text='Date')
        self.tree.heading('Time', text='Time')
        self.tree.heading('Countdown', text='Countdown')
        self.tree.heading('Status', text='Status')
        
        self.tree.column('Name', width=200)
        self.tree.column('Date', width=100)
        self.tree.column('Time', width=80)
        self.tree.column('Countdown', width=150)
        self.tree.column('Status', width=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Control buttons
        control_frame = tk.Frame(self.root, bg='#f0f0f0')
        control_frame.pack(fill='x', padx=20, pady=10)
        
        delete_btn = tk.Button(
            control_frame, 
            text="Delete Selected", 
            command=self.delete_meeting,
            bg='#f44336',
            fg='white',
            font=("Arial", 10, "bold"),
            padx=20
        )
        delete_btn.pack(side='left', padx=5)
        
        test_alert_btn = tk.Button(
            control_frame, 
            text="Test Alert", 
            command=self.test_alert,
            bg='#2196F3',
            fg='white',
            font=("Arial", 10, "bold"),
            padx=20
        )
        test_alert_btn.pack(side='left', padx=5)
        
        clear_all_btn = tk.Button(
            control_frame, 
            text="Clear All", 
            command=self.clear_all_meetings,
            bg='#FF9800',
            fg='white',
            font=("Arial", 10, "bold"),
            padx=20
        )
        clear_all_btn.pack(side='right', padx=5)
        
    def add_meeting(self):
        """Add a new meeting"""
        name = self.name_entry.get().strip()
        date_str = self.date_entry.get().strip()
        time_str = self.time_entry.get().strip()
        alert_minutes_str = self.alert_entry.get().strip()
        
        if not all([name, date_str, time_str]):
            messagebox.showerror("Error", "Please fill in all required fields")
            return
            
        try:
            # Parse date and time
            meeting_datetime = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
            alert_minutes = int(alert_minutes_str) if alert_minutes_str else 5
            
            # Check if meeting is in the future
            if meeting_datetime <= datetime.now():
                messagebox.showerror("Error", "Meeting time must be in the future")
                return
                
            meeting = {
                'id': len(self.meetings) + 1,
                'name': name,
                'datetime': meeting_datetime.isoformat(),
                'alert_minutes': alert_minutes,
                'alerted': False
            }
            
            self.meetings.append(meeting)
            self.save_meetings()
            self.update_meeting_list()
            
            # Clear entries
            self.name_entry.delete(0, tk.END)
            self.time_entry.delete(0, tk.END)
            
            messagebox.showinfo("Success", f"Meeting '{name}' added successfully!")
            
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid date/time format: {e}")
            
    def delete_meeting(self):
        """Delete selected meeting"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a meeting to delete")
            return
            
        item = self.tree.item(selected[0])
        meeting_name = item['values'][0]
        
        if messagebox.askyesno("Confirm", f"Delete meeting '{meeting_name}'?"):
            # Find and remove meeting
            self.meetings = [m for m in self.meetings if m['name'] != meeting_name]
            self.save_meetings()
            self.update_meeting_list()
            
    def clear_all_meetings(self):
        """Clear all meetings"""
        if messagebox.askyesno("Confirm", "Delete all meetings?"):
            self.meetings.clear()
            self.save_meetings()
            self.update_meeting_list()
            
    def update_meeting_list(self):
        """Update the meetings list display"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Add current meetings
        now = datetime.now()
        for meeting in self.meetings[:]:  # Copy list to avoid modification during iteration
            meeting_dt = datetime.fromisoformat(meeting['datetime'])
            
            # Remove past meetings
            if meeting_dt < now:
                self.meetings.remove(meeting)
                continue
                
            time_diff = meeting_dt - now
            
            # Format countdown
            if time_diff.total_seconds() > 0:
                days = time_diff.days
                hours, remainder = divmod(time_diff.seconds, 3600)
                minutes, seconds = divmod(remainder, 60)
                
                if days > 0:
                    countdown = f"{days}d {hours:02d}:{minutes:02d}:{seconds:02d}"
                else:
                    countdown = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
                    
                # Check if we should alert
                alert_time = meeting_dt - timedelta(minutes=meeting['alert_minutes'])
                if now >= alert_time and not meeting['alerted']:
                    status = "ALERTING!"
                    self.send_alert(meeting)
                    meeting['alerted'] = True
                elif now >= alert_time:
                    status = "Alerted"
                else:
                    status = "Waiting"
            else:
                countdown = "Now!"
                status = "NOW!"
                
            self.tree.insert('', 'end', values=(
                meeting['name'],
                meeting_dt.strftime("%Y-%m-%d"),
                meeting_dt.strftime("%H:%M"),
                countdown,
                status
            ))
            
        self.save_meetings()
        
    def send_alert(self, meeting):
        """Send alert notification"""
        meeting_dt = datetime.fromisoformat(meeting['datetime'])
        
        # Desktop notification
        try:
            notification.notify(
                title="Meeting Alert!",
                message=f"Meeting '{meeting['name']}' starts at {meeting_dt.strftime('%H:%M')}",
                app_name="Meeting Countdown",
                timeout=10
            )
        except Exception as e:
            print(f"Notification error: {e}")
            
        # Sound alert
        self.play_alert_sound()
        
        # Show popup
        self.root.after(0, lambda: self.show_alert_popup(meeting))
        
    def play_alert_sound(self):
        """Play alert sound"""
        try:
            # Create a simple beep sound
            frequency = 800  # Hz
            duration = 0.5   # seconds
            sample_rate = 22050
            frames = int(duration * sample_rate)
            
            # Generate sine wave
            import numpy as np
            wave_array = np.sin(2 * np.pi * frequency * np.linspace(0, duration, frames))
            wave_array = (wave_array * 32767).astype(np.int16)
            
            # Convert to stereo
            stereo_array = np.array([wave_array, wave_array]).T
            
            # Play sound
            sound = pygame.sndarray.make_sound(stereo_array)
            sound.play()
            
        except Exception as e:
            print(f"Sound error: {e}")
            # Fallback to system beep
            try:
                import winsound
                winsound.Beep(800, 500)
            except:
                pass
                
    def show_alert_popup(self, meeting):
        """Show alert popup window"""
        meeting_dt = datetime.fromisoformat(meeting['datetime'])
        
        alert_window = tk.Toplevel(self.root)
        alert_window.title("Meeting Alert!")
        alert_window.geometry("400x200")
        alert_window.configure(bg='#ffeb3b')
        
        # Make window stay on top
        alert_window.attributes('-topmost', True)
        
        # Center the window
        alert_window.transient(self.root)
        alert_window.grab_set()
        
        # Alert content
        tk.Label(
            alert_window, 
            text="⚠️ MEETING ALERT! ⚠️", 
            font=("Arial", 16, "bold"),
            bg='#ffeb3b',
            fg='#d32f2f'
        ).pack(pady=10)
        
        tk.Label(
            alert_window, 
            text=f"Meeting: {meeting['name']}", 
            font=("Arial", 12, "bold"),
            bg='#ffeb3b'
        ).pack(pady=5)
        
        tk.Label(
            alert_window, 
            text=f"Time: {meeting_dt.strftime('%H:%M')}", 
            font=("Arial", 12),
            bg='#ffeb3b'
        ).pack(pady=5)
        
        tk.Label(
            alert_window, 
            text=f"Starting in {meeting['alert_minutes']} minutes!", 
            font=("Arial", 11),
            bg='#ffeb3b',
            fg='#d32f2f'
        ).pack(pady=5)
        
        # Dismiss button
        tk.Button(
            alert_window, 
            text="Dismiss", 
            command=alert_window.destroy,
            bg='#4CAF50',
            fg='white',
            font=("Arial", 12, "bold"),
            padx=30,
            pady=5
        ).pack(pady=20)
        
        # Auto-close after 30 seconds
        alert_window.after(30000, alert_window.destroy)
        
    def test_alert(self):
        """Test the alert system"""
        test_meeting = {
            'name': 'Test Meeting',
            'datetime': (datetime.now() + timedelta(minutes=5)).isoformat(),
            'alert_minutes': 5,
            'alerted': False
        }
        self.send_alert(test_meeting)
        
    def start_timer_thread(self):
        """Start the background timer thread"""
        def timer_loop():
            while True:
                try:
                    self.root.after(0, self.update_meeting_list)
                    time.sleep(1)  # Update every second
                except:
                    break
                    
        timer_thread = threading.Thread(target=timer_loop, daemon=True)
        timer_thread.start()
        
    def save_meetings(self):
        """Save meetings to file"""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.meetings, f, indent=2)
        except Exception as e:
            print(f"Error saving meetings: {e}")
            
    def load_meetings(self):
        """Load meetings from file"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as f:
                    self.meetings = json.load(f)
        except Exception as e:
            print(f"Error loading meetings: {e}")
            self.meetings = []

def main():
    """Main function"""
    root = tk.Tk()
    app = MeetingCountdownApp(root)
    
    # Handle window closing
    def on_closing():
        app.save_meetings()
        root.destroy()
        
    root.protocol("WM_DELETE_WINDOW", on_closing)
    
    try:
        root.mainloop()
    except KeyboardInterrupt:
        on_closing()

if __name__ == "__main__":
    main()
