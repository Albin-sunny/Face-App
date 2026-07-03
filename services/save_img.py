import os
import cv2
import datetime
from db.db_utils import save_processed_image


def save_processed_image_service(user_id, image, operations):
    if image is None:
        raise ValueError("No image to save")

    save_dir = "data/processed_images"
    os.makedirs(save_dir, exist_ok=True)

    filename = f"user_{user_id}_{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}.jpg"
    image_path = os.path.join(save_dir, filename)

    cv2.imwrite(image_path, image)
    save_processed_image(user_id, image_path, operations)

    return image_path
