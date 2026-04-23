from pathlib import Path
import time

import cv2
import dlib
from imutils import face_utils

from utils import calculate_blink_ratio


class EyeStrainDetector:
    EAR_BLINK_THRESHOLD = 0.24
    NO_BLINK_WARNING_SECONDS = 15
    FACE_GRACE_PERIOD_SECONDS = 2

    def __init__(self):
        self.cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        if not self.cap.isOpened():
            self.cap.release()
            self.cap = cv2.VideoCapture(0)

        if not self.cap.isOpened():
            raise RuntimeError("Could not open the default camera.")

        model_path = Path(__file__).resolve().parent / "models" / "shape_predictor_68_face_landmarks.dat"
        if not model_path.exists():
            raise FileNotFoundError(f"Missing facial landmark model: {model_path}")

        self.detector = dlib.get_frontal_face_detector()
        self.predictor = dlib.shape_predictor(str(model_path))
        now = time.time()
        self.last_blink_time = now
        self.last_face_time = now
        self.blink_count = 0
        self.eyes_currently_closed = False
        self.latest_ear = 0.0

    def process_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            raise RuntimeError("Could not read a frame from the camera.")

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.detector(gray)
        current_time = time.time()
        fatigue_score = 0
        alert_active = False

        if faces:
            self.last_face_time = current_time
            largest_face = max(faces, key=lambda face: face.width() * face.height())
            shape = self.predictor(gray, largest_face)
            shape = face_utils.shape_to_np(shape)

            ear = calculate_blink_ratio(shape)
            self.latest_ear = ear

            if ear < self.EAR_BLINK_THRESHOLD:
                if not self.eyes_currently_closed:
                    self.blink_count += 1
                    self.last_blink_time = current_time
                self.eyes_currently_closed = True
            else:
                self.eyes_currently_closed = False

        face_recently_seen = current_time - self.last_face_time <= self.FACE_GRACE_PERIOD_SECONDS
        seconds_since_blink = current_time - self.last_blink_time

        if face_recently_seen and seconds_since_blink >= self.NO_BLINK_WARNING_SECONDS:
            fatigue_score = 5
            alert_active = True

        self._draw_status(frame, seconds_since_blink, alert_active, bool(faces), face_recently_seen)
        cv2.imshow("Monitoring", frame)
        return fatigue_score

    def _draw_status(self, frame, seconds_since_blink, alert_active, face_detected, face_recently_seen):
        color = (0, 0, 255) if alert_active else (0, 255, 0)
        status = "ALERT: Blink your eyes" if alert_active else "Monitoring"
        face_status = "Face: detected" if face_detected else "Face: lost"

        cv2.putText(frame, status, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        cv2.putText(frame, f"EAR: {self.latest_ear:.2f}", (10, 65), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(frame, f"Blinks: {self.blink_count}", (10, 95), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(
            frame,
            f"Since blink: {seconds_since_blink:.1f}s",
            (10, 125),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2,
        )
        cv2.putText(frame, face_status, (10, 155), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        if not face_recently_seen:
            cv2.putText(frame, "Align your face with the camera", (10, 185), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

    def exit_signal_received(self):
        key = cv2.waitKey(1)
        if key == ord("q"):
            print("[INFO] Exit signal received.")
            return True
        return False

    def cleanup(self):
        self.cap.release()
        cv2.destroyAllWindows()
