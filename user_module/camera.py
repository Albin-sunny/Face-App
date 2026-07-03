import cv2


class UserCameraLogic:
    def __init__(self, user_id):
        self.user_id = user_id
        self.cap = None
        self.camera_on = False
        self.frame = None

    def start_camera(self):
        if not self.camera_on:
            self.cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
            self.camera_on = True

    def stop_camera(self):
        self.camera_on = False
        if self.cap:
            self.cap.release()
            self.cap = None

    def read_frame(self):
        if self.camera_on and self.cap and self.cap.isOpened():
            ret, frame = self.cap.read()
            if ret:
                self.frame = frame.copy()  # prevent mixing/ghosting
                return self.frame
        return None
