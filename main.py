import time

from detector import EyeStrainDetector
from notifier import Notifier


REMINDER_COOLDOWN_SECONDS = 60
REMINDER_MESSAGE = "Time to rest your eyes!"


def main():
    detector = None
    notifier = None
    last_reminder_time = 0.0

    try:
        detector = EyeStrainDetector()
        notifier = Notifier()

        print("Eye protection monitoring started. Press 'q' to quit.")

        while True:
            fatigue_score = detector.process_frame()

            if fatigue_score >= 5 and time.time() - last_reminder_time >= REMINDER_COOLDOWN_SECONDS:
                print(f"[ALERT] {REMINDER_MESSAGE}")
                notifier.send_reminder(REMINDER_MESSAGE)
                last_reminder_time = time.time()

            if detector.exit_signal_received():
                break
    finally:
        if detector is not None:
            detector.cleanup()


if __name__ == "__main__":
    main()
