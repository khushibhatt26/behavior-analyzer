import time


class StressAnalyzer:

    def __init__(self):

        self.start_time = time.time()
        self.blink_history = []
        self.movement_history = []


    def update(self, blink_count, direction):

        current_time = time.time()

        self.blink_history.append((current_time, blink_count))

        if direction != "Center":
            self.movement_history.append(current_time)

        self.blink_history = [
            item for item in self.blink_history
            if current_time - item[0] < 60
        ]

        self.movement_history = [
            t for t in self.movement_history
            if current_time - t < 60
        ]


    def calculate_stress_score(self):

        if len(self.blink_history) < 2:
            return 0

        first_blink = self.blink_history[0][1]
        last_blink = self.blink_history[-1][1]

        blink_rate = last_blink - first_blink

        movement_count = len(self.movement_history)

        score = 0

        if blink_rate > 20:
            score += 40
        elif blink_rate > 15:
            score += 25
        elif blink_rate > 10:
            score += 10

        if movement_count > 30:
            score += 40
        elif movement_count > 20:
            score += 25
        elif movement_count > 10:
            score += 10

        return min(score, 100)