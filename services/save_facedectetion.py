import os
import cv2
import datetime
from db.db_utils import save_face_detection


def save_face_detection_service(user_id, frame, detections):
    os.makedirs("data/face_detections", exist_ok=True)

    filename = f"user_{user_id}_{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}.jpg"
    path = os.path.join("data/face_detections", filename)

    cv2.imwrite(path, frame)
    save_face_detection(user_id, path, detections)
