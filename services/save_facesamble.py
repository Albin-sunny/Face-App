import os
import cv2
import datetime
from db.db_utils import save_face_sample

def save_face_sample_service(user_id, face_img, count):
    base_dir = "data/face_data"
    user_dir = os.path.join(base_dir, f"user_{user_id}")
    os.makedirs(user_dir, exist_ok=True)

    ts = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"user_{user_id}_{count}_{ts}.jpg"
    path = os.path.join(user_dir, filename)

    cv2.imwrite(path, face_img)
    save_face_sample(user_id, path)
