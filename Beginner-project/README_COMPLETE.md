# Python Projects Collection - Complete Set

This collection contains **19 Python projects** divided into two sets, each with user-friendly command-line or GUI interfaces.

## 📦 All Projects Included

### Set 1: Basic Projects (9 projects)
1. **Calculator** - Basic arithmetic operations
2. **To-Do List CLI** - Task manager with persistent storage
3. **Dice Roller** - Roll dice with ASCII art
4. **Countdown Timer** - Visual countdown with progress bar
5. **Number Guessing Game** - Guess the number with hints
6. **Quiz App** - Multiple choice quizzes
7. **Tip Calculator** - Calculate tips and split bills
8. **Mad Libs Generator** - Create funny stories
9. **Currency Converter** - Convert between 20 currencies

### Set 2: Advanced Projects (10 projects)
10. **Digital Clock** - GUI clock with time display
11. **BMI Calculator** - Body Mass Index calculator
12. **Password Generator** - Generate secure passwords
13. **Hangman Game** - Classic word guessing game
14. **Alarm Clock** - Set alarms with notifications
15. **Weather App (API)** - Fetch weather data
16. **Random Joke Generator** - Tell jokes from various categories
17. **File Renamer Tool** - Batch rename files
18. **YouTube Video Downloader** - Download YouTube videos
19. **Email Slicer** - Extract username and domain from emails

---

## 🚀 Quick Start

### Requirements
- **Python 3.6+** (Python 3.8+ recommended)
- Most projects use **only standard library** modules

### Special Requirements

Some projects require additional packages:

```bash
# Digital Clock (requires tkinter - usually pre-installed)
# If missing on Linux:
sudo apt-get install python3-tk

# YouTube Video Downloader (requires yt-dlp)
pip install yt-dlp --break-system-packages

# Weather App (optional - works in demo mode without API)
# Get free API key from: https://openweathermap.org/api
```

### Running Projects

Simply run any project with Python:

```bash
python project_name.py
# or
python3 project_name.py
```

---

## 📖 Detailed Project Descriptions

### 1. Calculator (`calculator.py`)
Basic calculator with arithmetic operations.
- ➕ Addition, subtraction, multiplication, division
- 🛡️ Error handling for division by zero
- 🔄 Continuous operation mode

**Run:** `python calculator.py`

---

### 2. To-Do List CLI (`todo_list.py`)
Command-line task manager.
- ➕ Add, view, complete, and delete tasks
- 💾 Persistent storage (saves to `todos.json`)
- ✓ Mark tasks as completed
- 🗑️ Clear completed tasks

**Run:** `python todo_list.py`

---

### 3. Dice Roller (`dice_roller.py`)
Roll dice with various configurations.
- 🎲 ASCII art for 6-sided dice
- ⚙️ Custom dice (any sides, any quantity)
- 🎯 Quick presets (1d6, 2d6, 1d20, 3d6)
- 📊 Statistics for multiple rolls

**Run:** `python dice_roller.py`

---

### 4. Countdown Timer (`countdown_timer.py`)
Set timers with visual display.
- ⏱️ Custom timers with flexible time formats
- 🍅 Pomodoro and break timer presets
- 📊 Progress bar visualization
- 🔔 Audio alert on completion

**Run:** `python countdown_timer.py`

---

### 5. Number Guessing Game (`number_guessing_game.py`)
Guess the secret number.
- 🎮 Multiple difficulty levels
- 💡 Proximity hints
- 🏆 Score tracking
- 📊 Game statistics

**Run:** `python number_guessing_game.py`

---

### 6. Quiz App (`quiz_app.py`)
Take quizzes on various topics.
- 📚 Categories: General Knowledge, Science, Programming, Geography
- ❓ Multiple choice questions
- 📊 Score tracking and grading
- 🎲 Random mixed quiz mode

**Run:** `python quiz_app.py`

---

### 7. Tip Calculator (`tip_calculator.py`)
Calculate tips and split bills.
- 💵 Custom tip percentages
- 🍽️ Service quality-based suggestions
- 👥 Split bills among multiple people
- 📋 Quick reference tables

**Run:** `python tip_calculator.py`

---

### 8. Mad Libs Generator (`mad_libs_generator.py`)
Create funny stories.
- 📖 4 story templates (Adventure, School, Vacation, Superhero)
- ✍️ Interactive word collection
- 💾 Save stories to text files
- 🎲 Random template selection

**Run:** `python mad_libs_generator.py`

---

### 9. Currency Converter (`currency_converter.py`)
Convert between currencies.
- 💱 20 major world currencies
- 📊 Exchange rate calculations
- 📋 Quick reference tables
- 🔄 Compare across multiple currencies

**Note:** Uses sample exchange rates (not live data)

**Run:** `python currency_converter.py`

---

### 10. Digital Clock (`digital_clock.py`)
GUI digital clock display.
- 🕐 Real-time clock display
- 🔄 Toggle 12/24-hour format
- 📅 Date display
- 🎨 Styled GUI interface

**Requirements:** tkinter (usually pre-installed)

**Run:** `python digital_clock.py`

---

### 11. BMI Calculator (`bmi_calculator.py`)
Calculate Body Mass Index.
- 📏 Metric and Imperial units
- 📊 BMI category classification
- 💡 Health recommendations
- 🎯 Ideal weight range calculation

**Run:** `python bmi_calculator.py`

---

### 12. Password Generator (`password_generator.py`)
Generate secure passwords.
- 🔐 Customizable length and character types
- 💪 Password strength checker
- 📝 Passphrase generation
- 🔢 Batch generation
- 🔍 Password search/validation

**Run:** `python password_generator.py`

---

### 13. Hangman Game (`hangman_game.py`)
Classic word guessing game.
- 🎨 ASCII art hangman
- 📚 5 categories: Animals, Countries, Fruits, Technology, Sports
- 💡 Smart hints
- 📊 Statistics tracking

**Run:** `python hangman_game.py`

---

### 14. Alarm Clock (`alarm_clock.py`)
Set multiple alarms.
- ⏰ Multiple alarms support
- 🔔 Sound notifications
- ⚡ Quick alarm presets
- 🕐 12/24-hour format support

**Run:** `python alarm_clock.py`

---

### 15. Weather App (API) (`weather_app.py`)
Fetch weather information.
- 🌤️ Current weather data
- 📅 5-day forecast
- 🔄 Compare multiple cities
- 🎯 Detailed weather metrics

**Requirements:** 
- Free API key from [OpenWeatherMap](https://openweathermap.org/api)
- Set environment variable: `export OPENWEATHER_API_KEY='your_key'`
- Works in demo mode without API key

**Run:** `python weather_app.py`

---

### 16. Random Joke Generator (`random_joke_generator.py`)
Get random jokes.
- 😄 6 categories: Programming, Dad Jokes, Knock-Knock, Science, Animals, Food
- 💬 One-liner jokes
- 🎲 Joke of the day
- 🔍 Search jokes by keyword
- 📊 Statistics tracking

**Run:** `python random_joke_generator.py`

---

### 17. File Renamer Tool (`file_renamer_tool.py`)
Batch rename files.
- 📝 Add prefix/suffix
- 🔄 Find and replace
- 🔢 Sequential numbering
- 📊 Change case (upper/lower/title)
- 🗑️ Remove spaces/special characters
- 📅 Add date to filenames

**Run:** `python file_renamer_tool.py`

---

### 18. YouTube Video Downloader (`youtube_video_downloader.py`)
Download YouTube videos.
- 📥 Video download (multiple quality options)
- 🎵 Audio-only download (MP3)
- 📋 Playlist download
- ℹ️ Video information fetcher

**Requirements:** `pip install yt-dlp --break-system-packages`

**Run:** `python youtube_video_downloader.py`

---

### 19. Email Slicer (`email_slicer.py`)
Extract email components.
- ✉️ Split username and domain
- 🔍 Detailed email analysis
- 📊 Batch processing
- ✅ Email validation
- 💡 Generate email variations
- 🎯 Professional email suggestions

**Run:** `python email_slicer.py`

---

## 🎯 Installation Guide

### Step 1: Install Python

Check if Python is installed:
```bash
python --version
# or
python3 --version
```

If not installed, download from [python.org](https://www.python.org/downloads/)

### Step 2: Install Optional Dependencies

For YouTube Downloader:
```bash
pip install yt-dlp --break-system-packages
```

For Digital Clock (Linux only if missing):
```bash
sudo apt-get install python3-tk
```

### Step 3: Run Projects

Navigate to the project directory and run:
```bash
python project_name.py
```

---

## 💡 Tips & Tricks

### General Tips
- All CLI projects can be stopped with `Ctrl+C`
- Most projects have built-in help and instructions
- Files created by projects (todos.json, etc.) are saved in the same directory

### Project-Specific Tips

**To-Do List:**
- Tasks are automatically saved to `todos.json`
- You can edit the JSON file directly if needed

**Countdown Timer:**
- Supports formats: "5m", "90s", "1h", "1:30", "0:05:00"
- Use Pomodoro preset for productivity (25 min work, 5 min break)

**Password Generator:**
- Use passphrases for memorable but secure passwords
- Enable "exclude ambiguous" for easier reading (avoids il1Lo0O)

**File Renamer:**
- Always preview changes before applying
- Use sequential numbering for organizing photos/files

**Weather App:**
- Get free API key from OpenWeatherMap (100 calls/day)
- Set environment variable or edit script directly

**YouTube Downloader:**
- Respect copyright and terms of service
- Use audio download for music/podcasts
- Choose quality based on your needs (lower = faster download)

---

## 🛠️ Troubleshooting

### Common Issues

**"Command not found: python"**
- Try `python3` instead
- Install Python from python.org

**"No module named 'tkinter'"** (Digital Clock)
- Linux: `sudo apt-get install python3-tk`
- macOS: Usually pre-installed
- Windows: Reinstall Python with tkinter option

**"yt-dlp not found"** (YouTube Downloader)
- Install: `pip install yt-dlp --break-system-packages`
- Or use system package manager

**Weather App "Invalid API key"**
- Get free key from openweathermap.org
- Set environment variable: `export OPENWEATHER_API_KEY='your_key'`
- Or run in demo mode

---

## 📚 Learning Opportunities

These projects demonstrate:
- ✅ Functions and modular code organization
- ✅ File I/O operations (JSON, text files)
- ✅ Data structures (lists, dictionaries, sets)
- ✅ Control flow (loops, conditionals)
- ✅ Error handling (try/except blocks)
- ✅ String manipulation and formatting
- ✅ User input handling and validation
- ✅ Object-oriented programming (classes)
- ✅ API integration and HTTP requests
- ✅ GUI programming with tkinter
- ✅ Regular expressions
- ✅ Date/time handling
- ✅ File system operations
- ✅ Command-line interfaces

---

## 🎓 Customization Ideas

### Easy Modifications
- Add more questions to Quiz App
- Create new Mad Libs templates
- Add new joke categories
- Customize Digital Clock colors/fonts
- Add more currencies to Currency Converter

### Intermediate Modifications
- Add database to To-Do List
- Add recurring alarms to Alarm Clock
- Add weather alerts to Weather App
- Add undo functionality to File Renamer
- Add email validation API to Email Slicer

### Advanced Modifications
- Add GUI to any CLI project
- Add cloud sync to To-Do List
- Add subtitle download to YouTube Downloader
- Add batch URL processing to Weather App
- Add password strength analysis to Password Generator

---

## 📄 License

These projects are provided as educational examples. Feel free to use, modify, and distribute them as needed.

---

## 🤝 Contributing

These are starter projects designed for learning. Feel free to:
- Add new features
- Fix bugs
- Improve documentation
- Share your modifications

---

## ⚠️ Important Notes

### YouTube Downloader
- Respect YouTube's Terms of Service
- Only download content you have rights to
- Don't distribute copyrighted material

### Weather App
- Free API tier: 1000 calls/day
- Data updates every 10 minutes
- Requires internet connection

### Password Generator
- Generated passwords are cryptographically secure
- Store passwords in a password manager
- Never share passwords via email/text

### File Renamer
- Always preview changes before applying
- Creates backup is recommended for important files
- Cannot undo after changes are applied

---

## 📞 Getting Help

If you encounter issues:
1. Read the error message carefully
2. Check the Troubleshooting section
3. Verify all requirements are installed
4. Make sure you're using Python 3.6+

---

**Happy Coding! 🐍✨**

Created with ❤️ for learning Python programming
