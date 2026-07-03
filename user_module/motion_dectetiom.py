# motion_logic.py
import cv2
import numpy as np


class MotionDetector:
    def __init__(self, camera_index=0, min_area=1500):
        self.camera_index = camera_index
        self.min_area = min_area

        self.cap = None
        self.prev_gray = None
        self.running = False
        self.last_motion_frame = None

    def start(self):
        if self.running:
            return False

        self.cap = cv2.VideoCapture(self.camera_index)
        ret, frame = self.cap.read()
        if not ret:
            return False

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.GaussianBlur(gray, (21, 21), 0)

        self.prev_gray = gray
        self.running = True
        return True

    def stop(self):
        self.running = False
        if self.cap:
            self.cap.release()
            self.cap = None

    def process_frame(self):
        """
        Always returns a frame (mask),
        saves last_motion_frame only when motion exists
        """
        if not self.running or not self.cap:
            return None

        ret, frame = self.cap.read()
        if not ret:
            return None

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.GaussianBlur(gray, (21, 21), 0)

        diff = cv2.absdiff(self.prev_gray, gray)
        _, thresh = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)

        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
        thresh = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)
        thresh = cv2.dilate(thresh, None, iterations=2)

        self.prev_gray = gray

        contours, _ = cv2.findContours(
            thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )

        motion_mask = np.zeros_like(thresh)
        motion_detected = False

        for cnt in contours:
            if cv2.contourArea(cnt) > self.min_area:
                cv2.drawContours(motion_mask, [cnt], -1, 255, -1)
                motion_detected = True

        if motion_detected:
            self.last_motion_frame = motion_mask

        return motion_mask
