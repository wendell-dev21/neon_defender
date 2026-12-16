from pathlib import Path


# ============================================================
# DIRETÓRIOS
# ============================================================

BASE_DIR = Path(
    __file__
).resolve().parent.parent


ASSETS_DIR = (
    BASE_DIR / "assets"
)


IMAGES_DIR = (
    ASSETS_DIR / "images"
)


SOUNDS_DIR = (
    ASSETS_DIR / "sounds"
)


MUSIC_DIR = (
    SOUNDS_DIR / "music"
)


EFFECTS_DIR = (
    SOUNDS_DIR / "effects"
)


FONTS_DIR = (
    ASSETS_DIR / "fonts"
)


# ============================================================
# IMAGENS
# ============================================================

PLAYER_IMAGE = (
    IMAGES_DIR / "player.png"
)


ENEMY_BASIC_IMAGE = (
    IMAGES_DIR / "enemy_basic.png"
)


ENEMY_FAST_IMAGE = (
    IMAGES_DIR / "enemy_fast.png"
)


ENEMY_HEAVY_IMAGE = (
    IMAGES_DIR / "enemy_heavy.png"
)


PLAYER_BULLET_IMAGE = (
    IMAGES_DIR / "bullet_player.png"
)


ENEMY_BULLET_IMAGE = (
    IMAGES_DIR / "bullet_enemy.png"
)


BACKGROUND_IMAGE = (
    IMAGES_DIR / "background.png"
)


# ============================================================
# MÚSICAS
# ============================================================

MENU_MUSIC = (
    MUSIC_DIR / "menu.wav"
)


WAVE1_MUSIC = (
    MUSIC_DIR / "wave1.wav"
)


WAVE2_MUSIC = (
    MUSIC_DIR / "wave2.wav"
)


WAVE3_MUSIC = (
    MUSIC_DIR / "wave3.wav"
)


VICTORY_MUSIC = (
    MUSIC_DIR / "victory.wav"
)


# ============================================================
# EFEITOS SONOROS
# ============================================================

SHOOT_SOUND = (
    EFFECTS_DIR / "shoot.wav"
)


EXPLOSION_SOUND = (
    EFFECTS_DIR / "explosion.wav"
)


HIT_SOUND = (
    EFFECTS_DIR / "hit.wav"
)


# ============================================================
# FONTE
# ============================================================

GAME_FONT = (
    FONTS_DIR / "game_font.ttf"
)