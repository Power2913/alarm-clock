
# Python CLI Alarm Clock

A simple command-line alarm clock built using Python.

## Features

- Create multiple alarms.
- View scheduled alarms.
- Delete alarms.
- Enable or disable alarms.
- Background alarm monitoring.
- Sound notifications.
- Snooze alarms for 5 minutes.

## Requirements

- Python 3.9+
- No external dependencies.

## Project Structure

alarm_clock/
├── main.py
├── alarm.py
├── scheduler.py
├── notifier.py
└── README.md

## How to Run

1. Open the project directory.
2. Run the following command:

   python main.py

3. Select an option from the CLI menu.

## Technical Implementation

- Object-Oriented Programming
- Python Dataclasses
- Threading
- Datetime
- In-memory alarm storage

## Limitations

- Alarms are not saved after application exit.
- Application must remain running for alarms to trigger.
- Sound behaviour depends on operating system support.
