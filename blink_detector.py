import numpy as np
from utils import distance, get_landmark_point


class BlinkDetector:

    def __init__(self, threshold=0.20, consecutive_frames=2):
        self.threshold = threshold
        self.consecutive_frames = consecutive_frames
        self.frame_counter = 0
        self.blink_count = 0


    def eye_aspect_ratio(self, eye_points):

        vertical1 = distance(eye_points[1], eye_points[5])
        vertical2 = distance(eye_points[2], eye_points[4])
        horizontal = distance(eye_points[0], eye_points[3])

        ear = (vertical1 + vertical2) / (2.0 * horizontal)

        return ear


    def detect_blink(self, landmarks, frame_shape):

        left_eye_indices = [33, 160, 158, 133, 153, 144]

        eye_points = []

        for idx in left_eye_indices:
            point = get_landmark_point(landmarks, idx, frame_shape)
            eye_points.append(point)

        ear = self.eye_aspect_ratio(eye_points)

        if ear < self.threshold:
            self.frame_counter += 1
        else:
            if self.frame_counter >= self.consecutive_frames:
                self.blink_count += 1

            self.frame_counter = 0

        return ear, self.blink_count