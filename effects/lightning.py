import cv2
import random

def draw_lightning(frame, x1, y1, x2, y2):
    overlay = frame.copy()

    points = [
        (x1, y1)
    ]

    segments = 12

    for i in range(1, segments):
        t = i / segments

        x = int(
            x1 + (x2 - x1) * t
        )

        y = int(
            y1 + (y2 - y1) * t
        )

        # случайное отклонение
        x += random.randint(-15, 15)
        y += random.randint(-15, 15)

        points.append((x, y))

    points.append((x2, y2))

    # свечение
    for thickness in [12, 8, 5]:
        cv2.polylines(
            overlay,
            [__import__("numpy").array(points)],
            False,
            (100, 100, 255),
            thickness
        )

    # яркое ядро
    cv2.polylines(
        overlay,
        [__import__("numpy").array(points)],
        False,
        (255, 255, 255),
        2
    )

    frame[:] = cv2.addWeighted(
        overlay,
        0.8,
        frame,
        0.2,
        0
    )