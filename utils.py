from scipy.spatial import distance as dist

def calculate_blink_ratio(shape):
    left_eye = shape[36:42]
    right_eye = shape[42:48]

    left_ratio = eye_aspect_ratio(left_eye)
    right_ratio = eye_aspect_ratio(right_eye)

    return (left_ratio + right_ratio) / 2

def eye_aspect_ratio(eye):
    A = dist.euclidean(eye[1], eye[5])
    B = dist.euclidean(eye[2], eye[4])
    C = dist.euclidean(eye[0], eye[3])
    return (A + B) / (2.0 * C)
