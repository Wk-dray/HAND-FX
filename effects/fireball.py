import cv2
import random
import math

def draw_fireball(frame, x, y, radius=45):
    overlay = frame.copy()

    # частицы огня
    for _ in range(35):
        angle = random.uniform(0, math.pi * 2)
        distance = random.uniform(0, radius)

        px = int(
            x + math.cos(angle) * distance
        )

        py = int(
            y + math.sin(angle) * distance
        )

        size = random.randint(2, 7)

        cv2.circle(
            overlay,
            (px, py),
            size,
            (0, random.randint(80, 180), 255),
            -1
        )

    # внешнее свечение
    for r in range(radius + 30, radius, -5):
        alpha = (
            radius + 30 - r
        ) / 30

        color = (
            0,
            int(60 * alpha),
            255
        )

        cv2.circle(
            overlay,
            (x, y),
            r,
            color,
            2
        )

    # ядро
    cv2.circle(
        overlay,
        (x, y),
        radius // 2,
        (0, 180, 255),
        -1
    )

    cv2.circle(
        overlay,
        (x, y),
        radius // 4,
        (180, 255, 255),
        -1
    )

    frame[:] = cv2.addWeighted(
        overlay,
        0.8,
        frame,
        0.2,
        0
    )