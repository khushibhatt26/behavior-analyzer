import numpy as np


def distance(p1, p2):
    return np.linalg.norm(np.array(p1) - np.array(p2))


def get_landmark_point(landmarks, index, frame_shape):

    h, w = frame_shape[:2]

    x = int(landmarks[index].x * w)
    y = int(landmarks[index].y * h)

    return (x, y)