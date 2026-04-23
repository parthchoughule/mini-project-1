from notifier import Notifier


print("[INFO] Initializing notifier...")
notifier = Notifier()

print("[INFO] Saying message...")
notifier.send_reminder("Hello! This is a test message for text to speech.")
print("[INFO] Finished.")
