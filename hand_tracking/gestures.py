import math

class GestureDetector:
    THUMB_TIP = 4

    INDEX_TIP = 8
    MIDDLE_TIP = 12
    RING_TIP = 16
    PINKY_TIP = 20

    INDEX_PIP = 6
    MIDDLE_PIP = 10
    RING_PIP = 14
    PINKY_PIP = 18

    def distance(self, a, b):
        return math.sqrt(
            (a.x - b.x) ** 2 +
            (a.y - b.y) ** 2
        )

    def is_finger_up(self, landmarks, tip, pip):
        return landmarks[tip].y < landmarks[pip].y

    def detect(self, landmarks):
        if landmarks is None:
            return "none"

        index = self.is_finger_up(
            landmarks,
            self.INDEX_TIP,
            self.INDEX_PIP
        )

        middle = self.is_finger_up(
            landmarks,
            self.MIDDLE_TIP,
            self.MIDDLE_PIP
        )

        ring = self.is_finger_up(
            landmarks,
            self.RING_TIP,
            self.RING_PIP
        )

        pinky = self.is_finger_up(
            landmarks,
            self.PINKY_TIP,
            self.PINKY_PIP
        )

        # указательный
        if (
            index
            and not middle
            and not ring
            and not pinky
        ):
            return "index"

        # peace
        if (
            index
            and middle
            and not ring
            and not pinky
        ):
            return "peace"

        # открытая ладонь
        if (
            index
            and middle
            and ring
            and pinky
        ):
            return "open"

        # кулак
        if (
            not index
            and not middle
            and not ring
            and not pinky
        ):
            return "fist"

        return "unknown"