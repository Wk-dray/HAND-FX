import cv2
from config import (
    CAMERA_INDEX,
    CAMERA_WIDTH,
    CAMERA_HEIGHT
)

class Webcam:

    def __init__(self):
        self.camera = cv2.VideoCapture(CAMERA_INDEX)

        self.camera.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            CAMERA_WIDTH
        )

        self.camera.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            CAMERA_HEIGHT
        )

        if not self.camera.isOpened():
            raise RuntimeError("Не удалось открыть веб-камеру.")

    def read(self):
        success, frame = self.camera.read()

        if not success:
            return None
        
        frame = cv2.flip(frame, 1)

        return frame

    def release(self):
        self.camera.release()