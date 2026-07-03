import cv2

def extract_face(frame, face_cascade):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.2, 5)

    if len(faces) == 0:
        return None

    x, y, w, h = faces[0]

    # ✅ COPY is CRITICAL (prevents mixed images)
    face = gray[y:y + h, x:x + w].copy()

    return cv2.resize(face, (200, 200))
