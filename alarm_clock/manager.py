import threading
import time
from datetime import datetime

from alarm_clock.models import Alarm


class AlarmManager:
    def __init__(self):
        self.alarms = []
        self.next_id = 1
        self.running = False
        self.monitor_thread = None

    def create_alarm(self, hour: int, minute: int, second: int):
        alarm = Alarm(
            id=self.next_id,
            hour=hour,
            minute=minute,
            second=second
        )

        self.alarms.append(alarm)
        self.next_id += 1

        return alarm

    def list_alarms(self):
        return self.alarms

    def delete_alarm(self, alarm_id: int):
        for alarm in self.alarms:
            if alarm.id == alarm_id:
                self.alarms.remove(alarm)
                return True

        return False

    def monitor_alarms(self):
        while self.running:
            now = datetime.now()

            for alarm in self.alarms:
                if (
                    not alarm.triggered
                    and now.hour == alarm.hour
                    and now.minute == alarm.minute
                    and now.second == alarm.second
                ):
                    print(
                        f"\n🚨 ALARM TRIGGERED | "
                        f"ID={alarm.id} | "
                        f"TIME={alarm.time_str}"
                    )

                    alarm.triggered = True

            time.sleep(1)

    def start_monitoring(self):
        self.running = True

        self.monitor_thread = threading.Thread(
            target=self.monitor_alarms,
            daemon=True
        )

        self.monitor_thread.start()

    def stop_monitoring(self):
        self.running = False

        if self.monitor_thread:
            self.monitor_thread.join(timeout=1)