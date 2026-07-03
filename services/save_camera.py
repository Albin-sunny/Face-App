import os
import cv2
from datetime import datetime
from db.db_utils import save_user_image


def save_user_image_service(user_id, frame, save_dir):
    if frame is None:
        return

    filename = f"face_{datetime.now().strftime('%Y%m%d%H%M%S')}.jpg"
    path = os.path.join(save_dir, filename)

    cv2.imwrite(path, frame)
    save_user_image(user_id, path)

    print("✅ Saved:", path)
