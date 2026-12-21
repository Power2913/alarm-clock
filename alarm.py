
# alarm.py

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Alarm:
    id: int
    time: str
    enabled: bool = True
    triggered: bool = False


class AlarmManager:

    def __init__(self):
        self.alarms = []
        self.next_id = 1

    def add_alarm(self, alarm_time: str) -> Alarm:
        # Validate time format
        try:
            datetime.strptime(alarm_time, "%H:%M")
        except ValueError:
            raise ValueError(
                "Invalid time format. Please use HH:MM (24-hour format)."
            )

        # Create alarm
        alarm = Alarm(
            id=self.next_id,
            time=alarm_time,
            enabled=True
        )

        self.alarms.append(alarm)
        self.next_id += 1

        return alarm

    def list_alarms(self) -> list:
        return self.alarms

    def get_alarm(self, alarm_id: int) -> Optional[Alarm]:
        for alarm in self.alarms:
            if alarm.id == alarm_id:
                return alarm

        return None

    def delete_alarm(self, alarm_id: int) -> bool:
        alarm = self.get_alarm(alarm_id)

        if alarm:
            self.alarms.remove(alarm)
            return True

        return False

    def toggle_alarm(self, alarm_id: int) -> bool:
        alarm = self.get_alarm(alarm_id)

        if alarm:
            alarm.enabled = not alarm.enabled
            return True

        return False
