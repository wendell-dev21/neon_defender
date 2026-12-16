import sys
import random
import pygame

from .settings import (
    WIDTH,
    HEIGHT,
    FPS,
    DARK_BLUE,
    BLUE,
    CYAN,
    GREEN,
    PINK,
    RED,
    YELLOW,
    WHITE,
    GRAY,
    create_fonts
)

from .background import Background

from .player import Player

from .bullet import Bullet

from .wave import create_wave

from .assets import (
    ENEMY_BULLET_IMAGE,
    EXPLOSION_SOUND,
    HIT_SOUND,
    MENU_MUSIC,
    WAVE1_MUSIC,
    WAVE2_MUSIC,
    WAVE3_MUSIC,
    VICTORY_MUSIC
)


class Game:

    def __init__(self):

        pygame.init()

        pygame.mixer.init()

        self.screen = (
            pygame.display.set_mode(
                (WIDTH, HEIGHT)
            )
        )

        pygame.display.set_caption(
            "NEON DEFENDER"
        )

        self.clock = (
            pygame.time.Clock()
        )

        self.fonts = (
            create_fonts()
        )

        self.background = (
            Background()
        )

        self.state = "menu"

        self.player = None

        self.enemies = []

        self.bullets = []

        self.level = 1

        self.frame = 0

        self.enemy_shot_timer = 0

        # Música inicial
        self.play_music(
            MENU_MUSIC
        )

    # ========================================================
    # MÚSICA
    # ========================================================

    def play_music(self, music_path):

        try:

            pygame.mixer.music.stop()

            pygame.mixer.music.load(
                music_path
            )

            pygame.mixer.music.set_volume(
                0.35
            )

            pygame.mixer.music.play(-1)

        except pygame.error as error:

            print(
                f"Erro ao carregar música: {error}"
            )

    # ========================================================
    # TEXTO
    # ========================================================

    def draw_text(
        self,
        text,
        font,
        color,
        x,
        y,
        center=True
    ):

        surface = (
            self.fonts[font].render(
                text,
                True,
                color
            )
        )

        if center:

            rect = (
                surface.get_rect(
                    center=(x, y)
                )
            )

        else:

            rect = (
                surface.get_rect(
                    topleft=(x, y)
                )
            )

        self.screen.blit(
            surface,
            rect
        )

    # ========================================================
    # MENU
    # ========================================================

    def draw_menu(self):

        self.background.draw(
            self.screen
        )

        self.draw_text(
            "NEON DEFENDER",
            "title",
            CYAN,
            WIDTH // 2,
            115
        )

        self.draw_text(
            "A última linha de defesa",
            "normal",
            WHITE,
            WIDTH // 2,
            175
        )

        pygame.draw.rect(

            self.screen,

            DARK_BLUE,

            (
                170,
                235,
                560,
                210
            ),

            border_radius=12
        )

        pygame.draw.rect(

            self.screen,

            BLUE,

            (
                170,
                235,
                560,
                210
            ),

            2,

            border_radius=12
        )

        self.draw_text(
            "CONTROLES",
            "normal",
            YELLOW,
            WIDTH // 2,
            270
        )

        self.draw_text(
            "A / D ou ← / →  –  Mover",
            "small",
            WHITE,
            WIDTH // 2,
            315
        )

        self.draw_text(
            "ESPAÇO  –  Atirar",
            "small",
            WHITE,
            WIDTH // 2,
            350
        )

        self.draw_text(
            "ESC  –  Voltar ao menu",
            "small",
            WHITE,
            WIDTH // 2,
            385
        )

        self.draw_text(
            "ENTER  –  Iniciar",
            "small",
            GREEN,
            WIDTH // 2,
            420
        )

        self.draw_text(
            "Destrua todos os drones antes que eles alcancem você!",
            "small",
            GRAY,
            WIDTH // 2,
            500
        )

        self.draw_text(
            "ENTER para começar",
            "normal",
            PINK,
            WIDTH // 2,
            580
        )

    # ========================================================
    # INICIAR JOGO
    # ========================================================

    def start_game(self):

        self.player = Player()

        self.level = 1

        self.enemies = (
            create_wave(
                self.level
            )
        )

        self.bullets = []

        self.frame = 0

        self.enemy_shot_timer = 0

        self.state = "playing"

        self.play_music(
            WAVE1_MUSIC
        )

    # ========================================================
    # EVENTOS
    # ========================================================

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                pygame.quit()

                sys.exit()

            if (
                event.type
                != pygame.KEYDOWN
            ):

                continue

            # ------------------------------------------------
            # MENU
            # ------------------------------------------------

            if self.state == "menu":

                if (
                    event.key
                    == pygame.K_RETURN
                ):

                    self.start_game()

            # ------------------------------------------------
            # JOGO
            # ------------------------------------------------

            elif self.state == "playing":

                if (
                    event.key
                    == pygame.K_ESCAPE
                ):

                    self.state = "menu"

                    self.play_music(
                        MENU_MUSIC
                    )

                elif (
                    event.key
                    == pygame.K_SPACE
                ):

                    bullet = (
                        self.player.shoot()
                    )

                    if bullet:

                        self.bullets.append(
                            bullet
                        )

            # ------------------------------------------------
            # VITÓRIA / DERROTA
            # ------------------------------------------------

            elif self.state in (
                "victory",
                "game_over"
            ):

                if (
                    event.key
                    == pygame.K_RETURN
                ):

                    self.start_game()

                elif (
                    event.key
                    == pygame.K_ESCAPE
                ):

                    self.state = "menu"

                    self.play_music(
                        MENU_MUSIC
                    )

    # ========================================================
    # UPDATE
    # ========================================================

    def update(self):

        if self.state != "playing":

            return

        self.frame += 1

        keys = pygame.key.get_pressed()

        self.player.update(
            keys
        )

        # ----------------------------------------------------
        # TIROS
        # ----------------------------------------------------

        for bullet in self.bullets[:]:

            bullet.update()

            if (
                bullet.y < -20
                or bullet.y > HEIGHT + 20
            ):

                self.bullets.remove(
                    bullet
                )

        # ----------------------------------------------------
        # INIMIGOS
        # ----------------------------------------------------

        for enemy in self.enemies:

            enemy.update(
                self.frame
            )

            if (
                enemy.y
                > HEIGHT - 140
            ):

                self.player.lives = 0

                self.state = (
                    "game_over"
                )

                pygame.mixer.music.stop()

        # ----------------------------------------------------
        # TIROS DOS INIMIGOS
        # ----------------------------------------------------

        self.enemy_shot_timer += 1

        shot_interval = max(
            25,
            90 - self.level * 8
        )

        if (
            self.enemy_shot_timer
            >= shot_interval
            and self.enemies
        ):

            self.enemy_shot_timer = 0

            shooter = random.choice(
                self.enemies
            )

            enemy_bullet_image = (
                pygame.image.load(
                    ENEMY_BULLET_IMAGE
                ).convert_alpha()
            )

            self.bullets.append(

                Bullet(

                    shooter.x,

                    shooter.y + 20,

                    5
                    + self.level * 0.3,

                    RED,

                    False,

                    enemy_bullet_image
                )
            )

        # ----------------------------------------------------
        # COLISÕES
        # ----------------------------------------------------

        self.check_collisions()

        # ----------------------------------------------------
        # PRÓXIMA WAVE
        # ----------------------------------------------------

        if (
            not self.enemies
            and self.state == "playing"
        ):

            self.level += 1

            # ------------------------------------------------
            # VITÓRIA
            # ------------------------------------------------

            if self.level > 3:

                self.state = (
                    "victory"
                )

                self.play_music(
                    VICTORY_MUSIC
                )

            # ------------------------------------------------
            # NOVA WAVE
            # ------------------------------------------------

            else:

                self.enemies = (
                    create_wave(
                        self.level
                    )
                )

                if self.level == 2:

                    self.play_music(
                        WAVE2_MUSIC
                    )

                elif self.level == 3:

                    self.play_music(
                        WAVE3_MUSIC
                    )

    # ========================================================
    # COLISÕES
    # ========================================================

    def check_collisions(self):

        # ----------------------------------------------------
        # TIROS DO JOGADOR
        # ----------------------------------------------------

        for bullet in self.bullets[:]:

            if not bullet.player_bullet:

                continue

            for enemy in self.enemies[:]:

                if (
                    bullet.rect()
                    .colliderect(
                        enemy.rect()
                    )
                ):

                    if (
                        bullet
                        in self.bullets
                    ):

                        self.bullets.remove(
                            bullet
                        )

                    enemy.hp -= 1

                    if enemy.hp <= 0:

                        self.player.score += (
                            enemy.points
                        )

                        try:

                            explosion = (
                                pygame.mixer.Sound(
                                    EXPLOSION_SOUND
                                )
                            )

                            explosion.play()

                        except pygame.error:

                            pass

                        if (
                            enemy
                            in self.enemies
                        ):

                            self.enemies.remove(
                                enemy
                            )

                    break

        # ----------------------------------------------------
        # TIROS DOS INIMIGOS
        # ----------------------------------------------------

        for bullet in self.bullets[:]:

            if bullet.player_bullet:

                continue

            if (
                bullet.rect()
                .colliderect(
                    self.player.rect()
                )
            ):

                if (
                    bullet
                    in self.bullets
                ):

                    self.bullets.remove(
                        bullet
                    )

                self.player.hit()

                try:

                    hit_sound = (
                        pygame.mixer.Sound(
                            HIT_SOUND
                        )
                    )

                    hit_sound.play()

                except pygame.error:

                    pass

                if (
                    self.player.lives
                    <= 0
                ):

                    self.state = (
                        "game_over"
                    )

                    pygame.mixer.music.stop()

    # ========================================================
    # HUD
    # ========================================================

    def draw_hud(self):

        self.draw_text(

            f"SCORE: {self.player.score}",

            "small",

            WHITE,

            20,

            15,

            center=False
        )

        self.draw_text(

            f"VIDAS: {self.player.lives}",

            "small",

            GREEN,

            WIDTH - 130,

            15,

            center=False
        )

        self.draw_text(

            f"FASE: {self.level}",

            "small",

            YELLOW,

            WIDTH // 2,

            25
        )

    # ========================================================
    # GAME OVER
    # ========================================================

    def draw_game_over(self):

        overlay = pygame.Surface(
            (WIDTH, HEIGHT)
        )

        overlay.set_alpha(190)


        self.screen.blit(
            overlay,
            (0, 0)
        )

        self.draw_text(
            "DERROTA",
            "big",
            RED,
            WIDTH // 2,
            250
        )

        self.draw_text(
            f"Pontuação: {self.player.score}",
            "normal",
            WHITE,
            WIDTH // 2,
            330
        )

        self.draw_text(
            "ENTER – tentar novamente",
            "normal",
            GREEN,
            WIDTH // 2,
            420
        )

        self.draw_text(
            "ESC – menu",
            "small",
            GRAY,
            WIDTH // 2,
            470
        )

    # ========================================================
    # VITÓRIA
    # ========================================================

    def draw_victory(self):

        overlay = pygame.Surface(
            (WIDTH, HEIGHT)
        )

        overlay.set_alpha(190)

        self.screen.blit(
            overlay,
            (0, 0)
        )

        self.draw_text(
            "SETOR SEGURO!",
            "big",
            GREEN,
            WIDTH // 2,
            250
        )

        self.draw_text(
            "Você destruiu a frota invasora.",
            "normal",
            WHITE,
            WIDTH // 2,
            330
        )

        self.draw_text(
            f"Pontuação final: {self.player.score}",
            "normal",
            YELLOW,
            WIDTH // 2,
            380
        )

        self.draw_text(
            "ENTER – jogar novamente",
            "normal",
            CYAN,
            WIDTH // 2,
            450
        )

        self.draw_text(
            "ESC – menu",
            "small",
            GRAY,
            WIDTH // 2,
            500
        )

    # ========================================================
    # DESENHO
    # ========================================================

    def draw(self):

        self.background.draw(
            self.screen
        )

        # ----------------------------------------------------
        # MENU
        # ----------------------------------------------------

        if self.state == "menu":

            self.draw_menu()

        # ----------------------------------------------------
        # JOGANDO
        # ----------------------------------------------------

        elif self.state == "playing":

            for bullet in self.bullets:

                bullet.draw(
                    self.screen
                )

            for enemy in self.enemies:

                enemy.draw(
                    self.screen
                )

            self.player.draw(
                self.screen
            )

            self.draw_hud()

        # ----------------------------------------------------
        # DERROTA
        # ----------------------------------------------------

        elif self.state == "game_over":

            for bullet in self.bullets:

                bullet.draw(
                    self.screen
                )

            for enemy in self.enemies:

                enemy.draw(
                    self.screen
                )

            self.player.draw(
                self.screen
            )

            self.draw_hud()

            self.draw_game_over()

        # ----------------------------------------------------
        # VITÓRIA
        # ----------------------------------------------------

        elif self.state == "victory":

            self.player.draw(
                self.screen
            )

            self.draw_hud()

            self.draw_victory()

        pygame.display.flip()

    # ========================================================
    # LOOP PRINCIPAL
    # ========================================================

    def run(self):

        while True:

            self.clock.tick(
                FPS
            )

            self.handle_events()

            self.update()

            self.draw()