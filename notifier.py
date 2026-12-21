
# notifier.py

import sys
import time


class Notifier:

    def notify(self):
        """Play alarm sound and display notification."""

        print("\n" + "=" * 40)
        print("          WAKE UP! ALARM!")
        print("=" * 40)

        try:
            if sys.platform == "win32":
                import winsound

                # Play repeated alarm beeps
                for _ in range(5):
                    winsound.Beep(1000, 500)
                    time.sleep(0.3)

            else:
                # Terminal bell fallback
                for _ in range(5):
                    print("\a", end="", flush=True)
                    time.sleep(0.5)

        except Exception as error:
            print(f"Notification sound unavailable: {error}")

        print("\nAlarm notification completed.")
