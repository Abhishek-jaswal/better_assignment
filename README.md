# Alarm Clock CLI

A simple Python CLI-based Alarm Clock application designed with clean architecture and maintainability in mind.

## Features

- Create alarms
- List alarms
- Delete alarms
- Background monitoring thread
- Automatic alarm triggering
- Input validation
- Pytest support

## Project Structure

```text
alarm-clock/
│
├── main.py
├── requirements.txt
├── README.md
├── tests/
│   └── test_manager.py
│
└── alarm_clock/
    ├── __init__.py
    ├── models.py
    ├── manager.py
    └── cli.py
```

## Installation

```bash
git clone <repo-url>
cd alarm-clock
```

Create virtual environment:

```bash
python -m venv venv
```

Activate:

Linux/Mac:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Application

```bash
python main.py
```

## Run Tests

```bash
pytest -v
```

## Design Decisions

- Separation of concerns
- Thread-based monitoring
- In-memory storage
- Testable business logic
- Minimal dependencies

## Future Improvements

- Snooze support
- Recurring alarms
- JSON persistence
- Alarm labels
- Sound notifications
- Timezone support
