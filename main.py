import cv2
from camera.webcam import Webcam
from hand_tracking.tracker import HandTracker
from hand_tracking.gestures import GestureDetector
from effects.manager import EffectManager
from config import WINDOW_NAME

def get_hand_position(
    hand_landmarks,
    width,
    height
):
    landmark = hand_landmarks[9]
    x = int(
        landmark.x * width
    )

    y = int(
        landmark.y * height
    )
    return x, y

def main():
    camera = Webcam()
    tracker = HandTracker()
    gestures = GestureDetector()
    effects = EffectManager()

    print()
    print("==============================")
    print("          HAND FX")
    print("==============================")
    print()
    print("Жесты:")
    print()
    print("☝  Указательный -> магический круг")
    print("✊ Кулак        -> огненный шар")
    print("🖐 Ладонь       -> молния")
    print("✌  Два пальца   -> отключение эффекта")
    print()
    print("ESC -> выход")
    print()

    try:
        while True:
            frame = camera.read()

            if frame is None:
                break

            height, width = frame.shape[:2]

            # HAND TRACKING

            results = tracker.process(frame)

            tracker.draw_landmarks(
                frame,
                results
            )

            hands = []

            gesture = "none"

            # HANDS

            if results.hand_landmarks:
                for hand_landmarks in results.hand_landmarks:
                    position = get_hand_position(
                        hand_landmarks,
                        width,
                        height
                    )
                    hands.append(position)

                # first hand/жест первой руки
                gesture = gestures.detect(
                    results.hand_landmarks[0]
                )

            # EFFECT SELECTION

            if gesture == "index":
                effects.set_effect(
                    "magic"
                )

            elif gesture == "fist":
                effects.set_effect(
                    "fire"
                )

            elif gesture == "open":

                if len(hands) >= 2:
                    effects.set_effect(
                        "lightning"
                    )

                else:
                    effects.set_effect(
                        None
                    )

            elif gesture == "peace":
                effects.set_effect(
                    None
                )

            # DRAW EFFECT

            effects.draw(
                frame,
                hands
            )

            # UI

            cv2.putText(
                frame,
                f"Gesture: {gesture}",
                (30, 45),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255, 255, 255),
                2
            )

            cv2.putText(
                frame,
                f"Hands: {len(hands)}",
                (30, 85),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2
            )

            # SHOW

            cv2.imshow(
                WINDOW_NAME,
                frame
            )

            key = cv2.waitKey(1) & 0xFF

            if key == 27:
                break

    finally:
        camera.release()
        tracker.close()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()