import cv2


def to_gray(img):
    # Same logic as before
    if len(img.shape) == 3:
        return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return img


def resize_image(img, width=800, height=600):
    return cv2.resize(img, (width, height))


def draw_rectangle(img):
    out = img.copy()

    # convert grayscale → BGR for color drawing
    if len(out.shape) == 2:
        out = cv2.cvtColor(out, cv2.COLOR_GRAY2BGR)

    cv2.rectangle(out, (100, 100), (300, 300), (255, 0, 0), 2)
    return out


def put_text(img, text):
    out = img.copy()

    # convert grayscale → BGR for color text
    if len(out.shape) == 2:
        out = cv2.cvtColor(out, cv2.COLOR_GRAY2BGR)

    cv2.putText(
        out, text, (50, 100),
        cv2.FONT_HERSHEY_SIMPLEX, 1,
        (255, 0, 0), 2
    )
    return out


def gaussian_blur(img):
    img = to_gray(img)
    return cv2.GaussianBlur(img, (5, 5), 0)


def median_blur(img):
    img = to_gray(img)
    return cv2.medianBlur(img, 5)


def edge_detection(img):
    img = to_gray(img)
    blurred = cv2.GaussianBlur(img, (5, 5), 0)
    return cv2.Canny(blurred, 50, 150)
