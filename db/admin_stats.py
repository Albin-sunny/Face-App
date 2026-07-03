from collections import Counter
from bson import ObjectId
from db.db_connection import db


# ================= USER TOTAL COUNTS =================
def get_user_system_counts(user_id):
    uid = ObjectId(user_id)

    return {
        "processed_images": db.user_processed_images.count_documents({
            "user_id": uid
        }),

        "face_detections": db.face_detections.count_documents({
            "user_id": uid
        }),

        # ⚠️ motion_events saved as STRING user_id
        "motion_events": db.motion_events.count_documents({
            "$or": [
                {"user_id": user_id},
                {"user_id": uid}
            ]
        })
    }


# ================= IMAGE PROCESS OPERATIONS =================
def get_user_operation_stats(user_id):
    uid = ObjectId(user_id)
    counter = Counter()

    for doc in db.user_processed_images.find(
        {"user_id": uid},
        {"operation": 1}
    ):
        ops = doc.get("operation", [])
        if isinstance(ops, list):
            for op in ops:
                counter[op] += 1
        else:
            counter[ops] += 1

    return dict(counter)


# ================= FACE / EYE / SMILE =================
def get_user_detection_stats(user_id):
    uid = ObjectId(user_id)
    counter = Counter()

    for doc in db.face_detections.find(
        {"user_id": uid},
        {"detections": 1}
    ):
        for d in doc.get("detections", []):
            counter[d] += 1

    return dict(counter)
