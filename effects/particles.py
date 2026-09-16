import random
import math

class Particle:
    def __init__(self, x, y, vx, vy, life=30, size=4):
        self.x = x
        self.y = y

        self.vx = vx
        self.vy = vy

        self.life = life
        self.max_life = life

        self.size = size

    def update(self):
        self.x += self.vx
        self.y += self.vy

        self.vy += 0.08

        self.life -= 1

    def alive(self):
        return self.life > 0


class ParticleSystem:
    def __init__(self):
        self.particles = []

    def emit(self, x, y, amount=20):
        for _ in range(amount):
            angle = random.uniform(0, math.pi * 2)
            speed = random.uniform(1, 5)

            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed

            self.particles.append(
                Particle(
                    x,
                    y,
                    vx,
                    vy,
                    life=random.randint(20, 50),
                    size=random.randint(2, 6)
                )
            )

    def update(self):
        for particle in self.particles:
            particle.update()

        self.particles = [
            p for p in self.particles
            if p.alive()
        ]