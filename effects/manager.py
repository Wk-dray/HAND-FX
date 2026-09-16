from effects.magic_circle import draw_magic_circle
from effects.fireball import draw_fireball
from effects.lightning import draw_lightning

class EffectManager:
    def __init__(self):

        self.current_effect = None

    def set_effect(self, effect):

        self.current_effect = effect

    def draw(
        self,
        frame,
        hands
    ):

        if self.current_effect == "magic":
            if len(hands) > 0:
                x, y = hands[0]

                draw_magic_circle(
                    frame,
                    x,
                    y
                )

        elif self.current_effect == "fire":
            if len(hands) > 0:
                x, y = hands[0]

                draw_fireball(
                    frame,
                    x,
                    y
                )

        elif self.current_effect == "lightning":
            if len(hands) >= 2:
                x1, y1 = hands[0]
                x2, y2 = hands[1]

                draw_lightning(
                    frame,
                    x1,
                    y1,
                    x2,
                    y2
                )