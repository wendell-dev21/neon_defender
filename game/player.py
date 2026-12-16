import pygame

from .settings import (
    WIDTH,
    HEIGHT,
    CYAN
)

from .bullet import Bullet

from .assets import (
    PLAYER_IMAGE,
    PLAYER_BULLET_IMAGE,
    SHOOT_SOUND
)


class Player:

    def __init__(self):

        self.width = 58

        self.height = 32

        self.x = (
            WIDTH // 2
        )

        self.y = (
            HEIGHT - 70
        )

        self.speed = 6

        self.lives = 3

        self.score = 0

        self.shoot_cooldown = 0

        self.invulnerable = 0

        # ----------------------------------------------------
        # IMAGEM
        # ----------------------------------------------------

        self.image = (
            pygame.image.load(
                PLAYER_IMAGE
            ).convert_alpha()
        )

        self.image = (
            pygame.transform.scale(
                self.image,
                (70, 50)
            )
        )

        # ----------------------------------------------------
        # SOM
        # ----------------------------------------------------

        self.shoot_sound = (
            pygame.mixer.Sound(
                SHOOT_SOUND
            )
        )

    def rect(self):

        return pygame.Rect(

            self.x - self.width // 2,

            self.y - self.height // 2,

            self.width,

            self.height
        )

    def update(self, keys):

        if (
            keys[pygame.K_LEFT]
            or keys[pygame.K_a]
        ):

            self.x -= self.speed

        if (
            keys[pygame.K_RIGHT]
            or keys[pygame.K_d]
        ):

            self.x += self.speed

        self.x = max(

            self.width // 2,

            min(
                WIDTH - self.width // 2,
                self.x
            )
        )

        if self.shoot_cooldown > 0:

            self.shoot_cooldown -= 1

        if self.invulnerable > 0:

            self.invulnerable -= 1

    def shoot(self):

        if self.shoot_cooldown <= 0:

            self.shoot_cooldown = 14

            self.shoot_sound.play()

            bullet_image = (
                pygame.image.load(
                    PLAYER_BULLET_IMAGE
                ).convert_alpha()
            )

            return Bullet(

                self.x,

                self.y
                - self.height // 2,

                -9,

                CYAN,

                True,

                bullet_image
            )

        return None

    def hit(self):

        if self.invulnerable <= 0:

            self.lives -= 1

            self.invulnerable = 100

            return True

        return False

    def draw(self, screen):

        if self.invulnerable > 0:

            if (
                self.invulnerable // 5
            ) % 2 == 0:

                return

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