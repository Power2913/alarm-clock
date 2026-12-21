
# scheduler.py

import threading
import time
from datetime import datetime, timedelta


class AlarmScheduler:

    def __init__(self, alarm_manager, notifier):
        self.alarm_manager = alarm_manager
        self.notifier = notifier

        self.running = False
        self.thread = None

        # Stores currently ringing alarms and snooze deadlines
        self.active_alarms = {}
        self.snoozed_alarms = {}

        self.lock = threading.Lock()

    def start(self):
        """Start background monitoring."""

        if self.running:
            return

        self.running = True

        self.thread = threading.Thread(
            target=self._monitor,
            daemon=True
        )

        self.thread.start()
        print("Alarm scheduler started.")

    def stop(self):
        """Stop background monitoring."""

        self.running = False

        if self.thread and self.thread.is_alive():
            self.thread.join(timeout=2)

        print("Alarm scheduler stopped.")

    def _monitor(self):
        """Continuously monitor alarm times."""

        while self.running:

            now = datetime.now()
            current_time = now.strftime("%H:%M")

            with self.lock:

                alarms = self.alarm_manager.list_alarms()

                for alarm in alarms:

                    if not alarm.enabled:
                        continue

                    # Check snoozed alarms first
                    if alarm.id in self.snoozed_alarms:

                        if now >= self.snoozed_alarms[alarm.id]:
                            del self.snoozed_alarms[alarm.id]
                            self._trigger_alarm(alarm)

                        continue

                    # Trigger alarm only once per day
                    if (
                        alarm.time == current_time
                        and alarm.id not in self.active_alarms
                        and not alarm.triggered
                    ):
                        alarm.triggered = True
                        self._trigger_alarm(alarm)

                # Reset daily trigger status at midnight
                if current_time == "00:00":
                    for alarm in alarms:
                        alarm.triggered = False

            time.sleep(1)

    def _trigger_alarm(self, alarm):
        """Trigger an alarm."""

        self.active_alarms[alarm.id] = alarm

        print(
            f"\n\n!!! ALARM RINGING !!! "
            f"Alarm ID: {alarm.id} | Time: {alarm.time}"
        )

        self.notifier.notify()

    def snooze(self, alarm_id):
        """Snooze an active alarm for 5 minutes."""

        with self.lock:

            if alarm_id not in self.active_alarms:
                return False

            self.active_alarms.pop(alarm_id)

            self.snoozed_alarms[alarm_id] = (
                datetime.now() + timedelta(minutes=5)
            )

            return True

    def stop_alarm(self, alarm_id):
        """Stop an active alarm."""

        with self.lock:

            if alarm_id in self.active_alarms:
                del self.active_alarms[alarm_id]
                return True

            return False
