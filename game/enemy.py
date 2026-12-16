import math
import random
import pygame

from .settings import (
    PINK,
    PURPLE,
    YELLOW,
    GREEN
)

from .assets import (
    ENEMY_BASIC_IMAGE,
    ENEMY_FAST_IMAGE,
    ENEMY_HEAVY_IMAGE
)


class Enemy:

    def __init__(
        self,
        x,
        y,
        enemy_type,
        level
    ):

        self.x = x

        self.y = y

        self.start_x = x

        self.start_y = y

        self.type = enemy_type

        self.width = 42

        self.height = 30

        self.level = level

        if enemy_type == 0:

            self.color = PINK

            self.hp = 1

            self.points = 10

            self.speed = (
                1.0 + level * 0.1
            )

            image_path = (
                ENEMY_BASIC_IMAGE
            )

        elif enemy_type == 1:

            self.color = PURPLE

            self.hp = 2

            self.points = 25

            self.speed = (
                1.3 + level * 0.1
            )

            image_path = (
                ENEMY_FAST_IMAGE
            )

        else:

            self.color = YELLOW

            self.hp = 3

            self.points = 50

            self.speed = (
                1.6 + level * 0.12
            )

            image_path = (
                ENEMY_HEAVY_IMAGE
            )

        self.image = (
            pygame.image.load(
                image_path
            ).convert_alpha()
        )

        self.image = (
            pygame.transform.scale(
                self.image,
                (55, 45)
            )
        )

        self.phase = random.uniform(
            0,
            math.pi * 2
        )

    def rect(self):

        return pygame.Rect(

            self.x - self.width // 2,

            self.y - self.height // 2,

            self.width,

            self.height
        )

    def update(self, frame):

        if self.type == 0:

            self.x = (

                self.start_x

                + math.sin(
                    frame * 0.025
                    + self.phase
                ) * 70
            )

            self.y += (
                self.speed * 0.20
            )

        elif self.type == 1:

            self.x = (

                self.start_x

                + math.sin(
                    frame * 0.018
                    + self.phase
                ) * 110
            )

            self.y += (
                self.speed * 0.28
            )

        else:

            self.x = (

                self.start_x

                + math.sin(
                    frame * 0.012
                    + self.phase
                ) * 140
            )

            self.y += (
                self.speed * 0.35
            )

    def draw(self, screen):

        rect = (
            self.image.get_rect(
                center=(
                    int(self.x),
                    int(self.y)
                )
            )
        )

        screen.blit(
            self.image,
            rect
        )

        # Barra de vida

        for i in range(self.hp):

            pygame.draw.rect(

                screen,

                GREEN,

                (
                    int(self.x)
                    - 15
                    + i * 10,

                    int(self.y) - 30,

                    7,

                    3
                )
            )