import cv2


def detect_faces(frame, gray, face_cascade, draw=True):
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    if draw:
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
    return faces


def detect_eyes(frame, roi_gray, roi_color, eye_cascade):
    eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 10)
    for (ex, ey, ew, eh) in eyes:
        cv2.rectangle(
            roi_color,
            (ex, ey),
            (ex + ew, ey + eh),
            (255, 0, 0),
            2
        )


def detect_smiles(frame, roi_gray, roi_color, smile_cascade):
    smiles = smile_cascade.detectMultiScale(roi_gray, 1.7, 20)
    for (sx, sy, sw, sh) in smiles:
        cv2.rectangle(
            roi_color,
            (sx, sy),
            (sx + sw, sy + sh),
            (0, 0, 255),
            2
        )
