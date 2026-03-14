from utils import get_landmark_point


class HeadPoseDetector:

    def __init__(self, movement_threshold=15):

        self.prev_nose = None
        self.movement_threshold = movement_threshold


    def detect_head_movement(self, landmarks, frame_shape):

        nose_index = 1

        nose_point = get_landmark_point(landmarks, nose_index, frame_shape)

        direction = "Center"

        if self.prev_nose is not None:

            dx = nose_point[0] - self.prev_nose[0]
            dy = nose_point[1] - self.prev_nose[1]

            if dx > self.movement_threshold:
                direction = "Looking Right"

            elif dx < -self.movement_threshold:
                direction = "Looking Left"

            elif dy > self.movement_threshold:
                direction = "Looking Down"

            elif dy < -self.movement_threshold:
                direction = "Looking Up"

        self.prev_nose = nose_point

        return direction