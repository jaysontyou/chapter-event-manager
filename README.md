# Chapter Event Manager

A Python command-line application designed to help fraternity chapters organize, track, and manage chapter events.

## Features

- Create and delete events with unique IDs among existing events
- View all events in formatted tables
- Filter and sort upcoming events chronologically
- Automatically calculate days remaining and event status
- View event statistics and the next scheduled event
- Persistent JSON storage
- Reusable input validation
- Modular project architecture

## Technologies

- Python
- JSON
- Tabulate
- Git and GitHub

## Project Structure

| File | Description |
|---|---|
| main.py | Application menu and control flow |
| events.py | Event management and business logic |
| validators.py | Reusable input validation functions |
| storage.py | JSON data loading and saving |
| requirements.txt | Project dependencies |
| .gitignore | Files excluded from version control |

## Installation

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

### Main Menu

```text
========== Chapter Event Manager ==========

1. Create event
2. View all events
3. View upcoming events
4. Delete event
5. View statistics
6. Exit
```

## Concepts Practiced

- Modular programming
- Separation of concerns
- Exception handling
- Input validation
- File handling and JSON persistence
- Date and time manipulation
- External Python libraries
- Dependency management
- Version control

## Future Improvements

- SQLite database integration
- Web-based interface
- Event attendance tracking
- Member RSVP functionality

## Author

Jayson You
