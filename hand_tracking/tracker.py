import os
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from config import (
    MAX_HANDS,
    DETECTION_CONFIDENCE,
    TRACKING_CONFIDENCE
)

class HandTracker:

    # соединения между 21 точкой руки
    HAND_CONNECTIONS = [
        (0, 1), (1, 2), (2, 3), (3, 4),
        (0, 5), (5, 6), (6, 7), (7, 8),
        (5, 9), (9, 10), (10, 11), (11, 12),
        (9, 13), (13, 14), (14, 15), (15, 16),
        (13, 17), (17, 18), (18, 19), (19, 20),
        (0, 17)
    ]

    def __init__(self):

        # путь к модели
        base_dir = os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )

        model_path = os.path.join(
            base_dir,
            "models",
            "hand_landmarker.task"
        )

        if not os.path.exists(model_path):
            raise FileNotFoundError(
                f"Модель не найдена:\n{model_path}"
            )

        # настройки MediaPipe
        base_options = python.BaseOptions(
            model_asset_path=model_path
        )

        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            running_mode=vision.RunningMode.VIDEO,
            num_hands=MAX_HANDS,
            min_hand_detection_confidence=DETECTION_CONFIDENCE,
            min_hand_presence_confidence=DETECTION_CONFIDENCE,
            min_tracking_confidence=TRACKING_CONFIDENCE
        )

        self.detector = vision.HandLandmarker.create_from_options(
            options
        )

        self.timestamp_ms = 0

    def process(self, frame):

        # OpenCV BGR в RGB
        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        # MediaPipe Image
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        self.timestamp_ms += 1

        # детект рук
        results = self.detector.detect_for_video(
            mp_image,
            self.timestamp_ms
        )
        return results

    def draw_landmarks(self, frame, results):
        if not results.hand_landmarks:
            return

        height, width = frame.shape[:2]

        for hand_landmarks in results.hand_landmarks:

            # линии
            for start, end in self.HAND_CONNECTIONS:
                x1 = int(
                    hand_landmarks[start].x * width
                )

                y1 = int(
                    hand_landmarks[start].y * height
                )

                x2 = int(
                    hand_landmarks[end].x * width
                )

                y2 = int(
                    hand_landmarks[end].y * height
                )

                cv2.line(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

            # точки
            for landmark in hand_landmarks:
                x = int(
                    landmark.x * width
                )

                y = int(
                    landmark.y * height
                )

                cv2.circle(
                    frame,
                    (x, y),
                    4,
                    (255, 255, 255),
                    -1
                )

    def close(self):
        self.detector.close()