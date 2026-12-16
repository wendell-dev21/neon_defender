import pygame

from .settings import WHITE


class Bullet:

    def __init__(
        self,
        x,
        y,
        speed,
        color,
        player_bullet,
        image=None
    ):

        self.x = x

        self.y = y

        self.speed = speed

        self.color = color

        self.player_bullet = (
            player_bullet
        )

        self.image = image

        self.width = 5

        self.height = 15

        if self.image:

            self.image = (
                pygame.transform.scale(
                    self.image,
                    (10, 25)
                )
            )

            self.width = 10

            self.height = 25

    def rect(self):

        return pygame.Rect(

            self.x - self.width // 2,

            self.y - self.height // 2,

            self.width,

            self.height
        )

    def update(self):

        self.y += self.speed

    def draw(self, screen):

        if self.image:

            image_rect = (
                self.image.get_rect(
                    center=(
                        int(self.x),
                        int(self.y)
                    )
                )
            )

            screen.blit(
                self.image,
                image_rect
            )

        else:

            pygame.draw.rect(

                screen,

                self.color,

                self.rect(),

                border_radius=3
            )

            pygame.draw.circle(

                screen,

                WHITE,

                (
                    int(self.x),
                    int(self.y)
                ),

                2
            )