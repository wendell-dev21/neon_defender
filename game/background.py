import random
import pygame

from .settings import (
    WIDTH,
    HEIGHT,
    BLACK
)


class Background:

    def __init__(self):

        self.stars = []

        for _ in range(100):

            self.stars.append({

                "x": random.randint(
                    0,
                    WIDTH
                ),

                "y": random.randint(
                    0,
                    HEIGHT
                ),

                "speed": random.uniform(
                    0.4,
                    2.0
                ),

                "size": random.choice(
                    [1, 1, 1, 2]
                )
            })

    def draw(self, screen):

        screen.fill(BLACK)

        for star in self.stars:

            star["y"] += (
                star["speed"]
            )

            if star["y"] > HEIGHT:

                star["y"] = 0

                star["x"] = random.randint(
                    0,
                    WIDTH
                )

            pygame.draw.circle(

                screen,

                (80, 100, 150),

                (
                    int(star["x"]),
                    int(star["y"])
                ),

                star["size"]
            )