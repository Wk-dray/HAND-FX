import cv2
import math

def draw_magic_circle(frame, x, y, radius=80):
    overlay = frame.copy()

    # основной круг
    cv2.circle(
        overlay,
        (x, y),
        radius,
        (180, 50, 255),
        2
    )

    # второй круг
    cv2.circle(
        overlay,
        (x, y),
        radius - 12,
        (100, 180, 255),
        1
    )

    # внешние символы
    for i in range(8):
        angle = i * math.pi / 4

        x1 = int(
            x + math.cos(angle) * radius
        )

        y1 = int(
            y + math.sin(angle) * radius
        )

        x2 = int(
            x + math.cos(angle) * (radius + 15)
        )

        y2 = int(
            y + math.sin(angle) * (radius + 15)
        )

        cv2.line(
            overlay,
            (x1, y1),
            (x2, y2),
            (255, 100, 255),
            2
        )

    # треугольник
    points = []

    for i in range(3):
        angle = (
            -math.pi / 2 +
            i * 2 * math.pi / 3
        )

        px = int(
            x + math.cos(angle) * (radius - 20)
        )

        py = int(
            y + math.sin(angle) * (radius - 20)
        )

        points.append((px, py))

    cv2.polylines(
        overlay,
        [__import__("numpy").array(points)],
        True,
        (255, 150, 255),
        2
    )

    # свечение
    frame[:] = cv2.addWeighted(
        overlay,
        0.75,
        frame,
        0.25,
        0
    )