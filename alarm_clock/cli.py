from alarm_clock.manager import AlarmManager


class AlarmCLI:
    def __init__(self):
        self.manager = AlarmManager()

    def get_time_input(self):
        try:
            hour = int(input("Hour (0-23): "))
            minute = int(input("Minute (0-59): "))
            second = int(input("Second (0-59): "))

            if not (0 <= hour <= 23):
                raise ValueError("Hour must be between 0 and 23")

            if not (0 <= minute <= 59):
                raise ValueError("Minute must be between 0 and 59")

            if not (0 <= second <= 59):
                raise ValueError("Second must be between 0 and 59")

            return hour, minute, second

        except ValueError as e:
            print(f"Error: {e}")
            return None

    def create_alarm(self):
        result = self.get_time_input()

        if result is None:
            return

        hour, minute, second = result

        alarm = self.manager.create_alarm(
            hour,
            minute,
            second
        )

        print(
            f"Alarm created successfully "
            f"(ID={alarm.id})"
        )

    def list_alarms(self):
        alarms = self.manager.list_alarms()

        if not alarms:
            print("No alarms found")
            return

        print("\nID\tTIME")

        for alarm in alarms:
            print(
                f"{alarm.id}\t{alarm.time_str}"
            )

    def delete_alarm(self):
        try:
            alarm_id = int(
                input("Enter Alarm ID: ")
            )

            deleted = self.manager.delete_alarm(
                alarm_id
            )

            if deleted:
                print("Alarm deleted")
            else:
                print("Alarm not found")

        except ValueError:
            print("Invalid ID")

    def run(self):
        self.manager.start_monitoring()

        while True:
            print("\nAlarm Clock")
            print("1. Create Alarm")
            print("2. List Alarms")
            print("3. Delete Alarm")
            print("4. Exit")

            choice = input("Choose: ")

            if choice == "1":
                self.create_alarm()

            elif choice == "2":
                self.list_alarms()

            elif choice == "3":
                self.delete_alarm()

            elif choice == "4":
                self.manager.stop_monitoring()
                print("Goodbye")
                break

            else:
                print("Invalid option")