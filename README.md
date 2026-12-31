# Offline Notes v0.2

A lightweight, offline note-taking application built with Python and Tkinter. Designed for simplicity, privacy, and everyday note-taking.

## Features

- Minimalist dark-mode interface
- Fully offline functionality
- Local file storage
- Open and save `.txt` files
- Automatic notes directory creation
- Keyboard shortcuts
- No accounts or cloud storage required

## System Requirements

- Python 3
- Tkinter

## Installation — Ubuntu / Debian

Install Python and Tkinter:

```bash
sudo apt update
sudo apt install python3 python3-tk
```

Download `main.py` from this repository.

Navigate to your Downloads directory:

```bash
cd ~/Downloads
```

Launch the application:

```bash
python3 main.py
```

## Installation — Windows

1. Download and install Python from the official Python website.
2. Enable the Add Python to PATH option during installation, if available.
3. Download `main.py` from this repository.
4. Open Command Prompt in the directory containing `main.py`.

Launch the application:

```cmd
python main.py
```

## Keyboard Shortcuts

| Shortcut | Function |
|----------|----------|
| Ctrl + S | Save a note |
| Ctrl + O | Open a note |

## File Storage

The application automatically creates a dedicated notes directory.

**Linux:**

```text
/home/username/Documents/OfflineNotes/
```

**Windows:**

```text
C:\Users\Username\Documents\OfflineNotes\
```

All notes are stored locally. No internet connection is required to use the application.

## Operating System Compatibility

| Operating System | Status |
|------------------|--------|
| Ubuntu | Tested and working |
| Windows | Expected to work — untested |
| macOS | Expected to work — untested |

## Future Development

- Automatic saving
- Unsaved changes warnings
- Notes sidebar
- Search functionality
- Custom application icon
- Standalone Windows executable
- Ubuntu installation package

## Development

This application was created as a personal learning project to explore Python, graphical user interfaces, Linux, and software development with AI assistance.

## Version History

### v0.1
- Initial graphical interface
- Basic text editing
- Open and save functionality

### v0.2
- Dedicated notes directory
- Automatic directory creation
- Platform-independent storage paths

## Author

Karmyyy
