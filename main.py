
# main.py

from alarm import AlarmManager
from scheduler import AlarmScheduler
from notifier import Notifier


def display_menu():
    print("\n========== ALARM CLOCK ==========")
    print("1. Set New Alarm")
    print("2. View All Alarms")
    print("3. Delete Alarm")
    print("4. Enable/Disable Alarm")
    print("5. Snooze Active Alarm")
    print("6. Exit")
    print("=================================")


def main():
    alarm_manager = AlarmManager()
    notifier = Notifier()

    scheduler = AlarmScheduler(alarm_manager, notifier)
    scheduler.start()

    print("\nWelcome to Python CLI Alarm Clock!")

    try:
        while True:
            display_menu()

            choice = input("Enter your choice (1-6): ").strip()

            if choice == "1":
                alarm_time = input(
                    "Enter alarm time (HH:MM, 24-hour format): "
                ).strip()

                try:
                    alarm = alarm_manager.add_alarm(alarm_time)
                    print(
                        f"Alarm created successfully! "
                        f"ID: {alarm.id}, Time: {alarm.time}"
                    )
                except ValueError as error:
                    print(f"Error: {error}")

            elif choice == "2":
                alarms = alarm_manager.list_alarms()

                if not alarms:
                    print("No alarms scheduled.")
                else:
                    print("\n--- Scheduled Alarms ---")

                    for alarm in alarms:
                        status = "Enabled" if alarm.enabled else "Disabled"

                        print(
                            f"ID: {alarm.id} | "
                            f"Time: {alarm.time} | "
                            f"Status: {status}"
                        )

            elif choice == "3":
                try:
                    alarm_id = int(input("Enter Alarm ID to delete: "))

                    if alarm_manager.delete_alarm(alarm_id):
                        print("Alarm deleted successfully.")
                    else:
                        print("Alarm ID not found.")

                except ValueError:
                    print("Please enter a valid numeric Alarm ID.")

            elif choice == "4":
                try:
                    alarm_id = int(input("Enter Alarm ID: "))

                    if alarm_manager.toggle_alarm(alarm_id):
                        print("Alarm status updated successfully.")
                    else:
                        print("Alarm ID not found.")

                except ValueError:
                    print("Please enter a valid numeric Alarm ID.")

            elif choice == "5":
                try:
                    alarm_id = int(
                        input("Enter active Alarm ID to snooze: ")
                    )

                    if scheduler.snooze(alarm_id):
                        print("Alarm snoozed for 5 minutes.")
                    else:
                        print("Alarm is not currently active.")

                except ValueError:
                    print("Please enter a valid numeric Alarm ID.")

            elif choice == "6":
                print("Closing Alarm Clock. Goodbye!")
                break

            else:
                print("Invalid choice. Please select between 1 and 6.")

    except KeyboardInterrupt:
        print("\nApplication interrupted by user.")

    finally:
        scheduler.stop()


if __name__ == "__main__":
    main()
