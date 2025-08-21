# Meeting Countdown Application

A Python application that helps you manage meetings with countdown timers and alerts. Includes both a GUI version and a command-line version.

## Features

- ✅ Schedule meetings with date and time
- ⏰ Real-time countdown display
- 🔔 Customizable alert notifications (desktop notifications + sound)
- 💾 Persistent storage of meetings
- 🖥️ GUI and CLI interfaces
- 🎵 Audio alerts with system beeps
- 📱 Desktop notifications (cross-platform)

## Installation

1. **Install Python 3.7+** (if not already installed)

2. **Install required packages:**
   ```powershell
   cd meeting-countdown-app
   pip install -r requirements.txt
   ```

   If you encounter issues with numpy (required for pygame), you can install it separately:
   ```powershell
   pip install numpy
   ```

## Usage

### GUI Version (Recommended)

Run the graphical interface:
```powershell
python meeting_countdown.py
```

**Features:**
- Add meetings with name, date, time, and alert timing
- View all scheduled meetings in a table
- Real-time countdown updates
- Visual and audio alerts
- Delete individual meetings or clear all

### Command Line Version

For quick command-line usage:

**Add a meeting:**
```powershell
python simple_timer.py add "Team Meeting" 14:30 10
python simple_timer.py add "Lunch Break" "12:00 PM"
python simple_timer.py add "Call with Client" "in 2 hours" 15
```

**List upcoming meetings:**
```powershell
python simple_timer.py list
```

**Start monitoring (with alerts):**
```powershell
python simple_timer.py monitor
```

**Clear all meetings:**
```powershell
python simple_timer.py clear
```

## Time Formats Supported

- **24-hour format:** `14:30`, `09:15`
- **12-hour format:** `2:30 PM`, `9:15 AM`
- **Hour only:** `14`, `2 PM`
- **Relative time:** `in 30 minutes`, `in 2 hours`, `in 1 day`

## Examples

### GUI Examples
1. Launch the app: `python meeting_countdown.py`
2. Fill in the meeting details in the form
3. Click "Add Meeting"
4. Watch the countdown in real-time
5. Get alerted when it's time!

### CLI Examples

```powershell
# Schedule a meeting for 2:30 PM with 5-minute alert
python simple_timer.py add "Project Review" "2:30 PM" 5

# Schedule a meeting in 1 hour with 15-minute alert
python simple_timer.py add "Client Call" "in 1 hour" 15

# List all upcoming meetings
python simple_timer.py list

# Start monitoring for alerts
python simple_timer.py monitor
```

## File Structure

```
meeting-countdown-app/
├── meeting_countdown.py    # GUI version (main application)
├── simple_timer.py        # CLI version
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── meetings.json         # GUI app data (auto-created)
└── simple_meetings.json  # CLI app data (auto-created)
```

## Alert Types

1. **Desktop Notifications:** Cross-platform popup notifications
2. **Audio Alerts:** System beeps and generated tones
3. **Visual Alerts:** Popup windows (GUI) and console messages (CLI)

## Troubleshooting

### Common Issues

**1. Import errors (plyer, pygame):**
```powershell
pip install --upgrade pip
pip install plyer pygame numpy
```

**2. Audio not working:**
- Make sure your system volume is on
- On Windows, the app uses `winsound` as fallback
- On other systems, it uses terminal bell

**3. Desktop notifications not appearing:**
- Make sure notifications are enabled in your OS settings
- Some antivirus software may block notifications

**4. Python not found:**
```powershell
# Check if Python is installed
python --version
# or
python3 --version
```

### Dependencies

- **tkinter:** Usually comes with Python (for GUI)
- **plyer:** Cross-platform desktop notifications
- **pygame:** Audio playback
- **numpy:** Required by pygame for sound generation

## Tips

1. **Use descriptive meeting names** for better organization
2. **Set appropriate alert times** (5-15 minutes is usually good)
3. **Keep the GUI app running** for real-time updates
4. **Use CLI for quick scheduling** when you're already in terminal
5. **Test alerts** using the "Test Alert" button in GUI

## Advanced Usage

### Running in Background
You can run the CLI monitor in the background:
```powershell
# Start monitoring and minimize window
python simple_timer.py monitor
```

### Batch Scheduling
Create a script to add multiple meetings:
```powershell
python simple_timer.py add "Morning Standup" "09:00" 5
python simple_timer.py add "Lunch Break" "12:00" 5
python simple_timer.py add "Afternoon Review" "15:30" 10
```

## License

This is a simple utility application created for personal use. Feel free to modify and distribute as needed.

## Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Make sure all dependencies are installed
3. Verify your Python version is 3.7+
4. Check that your system allows notifications and audio
