import os
import cv2
import time
from db.db_utils import save_motion_event


def save_motion_event_service(user_id, frame):
    os.makedirs("data/motion_images", exist_ok=True)

    filename = f"user_{user_id}_{int(time.time())}.jpg"
    path = os.path.join("data/motion_images", filename)

    cv2.imwrite(path, frame)
    save_motion_event(user_id, path)
