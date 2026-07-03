from db.db_connection import db
import datetime
from bson import ObjectId



# ---------- USERS ----------
def save_user(email, password):
    return db.users.insert_one({
        "email": email,
        "password": password,
        "role": "user",
        "created_at": datetime.datetime.now()
    }).inserted_id   # 👈 RETURN USER ID

def get_user_by_email(email):
    return db.users.find_one({"email": email})

# ---------- USER IMAGES ----------
def save_user_image(user_id, image_path):
    db.user_images.insert_one({
        "user_id": ObjectId(user_id),
        "image_path": image_path,
        "created_at": datetime.datetime.now()
    })

def get_user_images(user_id):
    return list(db.user_images.find({"user_id": ObjectId(user_id)}))

#this for img process
def save_processed_image(user_id, image_path, operation):
    db.user_processed_images.insert_one({
        "user_id": ObjectId(user_id),
        "image_path": image_path,
        "operation": operation,
        "created_at": datetime.datetime.now()
    })
def get_processed_images(user_id):
    return list(db.user_processed_images.find({
        "user_id": ObjectId(user_id)
    }))


# ---------- FACE DETECTION SAVES ----------
def save_face_detection(user_id, image_path, detections):
    db.face_detections.insert_one({
        "user_id": ObjectId(user_id),
        "image_path": image_path,
        "detections": detections,  # 👈 ARRAY of list face ,eye and smile
        "created_at": datetime.datetime.now()
    })
def get_face_detections(user_id):
    return list(db.face_detections.find({
        "user_id": ObjectId(user_id)
    }))

# ---------- FACE DATASET for data collection (LEVEL 5) ----------
def save_face_sample(user_id, image_path):
    db.face_samples.insert_one({
        "user_id": ObjectId(user_id),
        "image_path": image_path,
        "created_at": datetime.datetime.now()
    })

def get_face_samples(user_id):
    return list(db.face_samples.find({
        "user_id": ObjectId(user_id)
    }))

# ---------- motion dectection ----------
def save_motion_event(user_id, image_path):
    db.motion_events.insert_one({
        "user_id":ObjectId(user_id),
        "image_path": image_path,
        "created_at": datetime.datetime.now()
    })

def get_motion_events(user_id):
    return list(db.motion_events.find({
        "user_id": ObjectId(user_id)
    }))
