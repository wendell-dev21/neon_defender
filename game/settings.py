import pygame


# ============================================================
# CONFIGURAÇÕES
# ============================================================

WIDTH = 900
HEIGHT = 700
FPS = 60

TITLE = "NEON DEFENDER"


# ============================================================
# CORES
# ============================================================

BLACK = (5, 7, 20)

DARK_BLUE = (10, 15, 40)

BLUE = (50, 170, 255)

CYAN = (0, 255, 220)

GREEN = (80, 255, 140)

PURPLE = (180, 80, 255)

PINK = (255, 70, 180)

RED = (255, 70, 80)

YELLOW = (255, 230, 70)

WHITE = (240, 245, 255)

GRAY = (120, 130, 150)


# ============================================================
# FONTES
# ============================================================

def create_fonts():

    return {
        "small": pygame.font.SysFont(
            "consolas",
            20
        ),

        "normal": pygame.font.SysFont(
            "consolas",
            28,
            bold=True
        ),

        "big": pygame.font.SysFont(
            "consolas",
            58,
            bold=True
        ),

        "title": pygame.font.SysFont(
            "consolas",
            76,
            bold=True
        )
    }