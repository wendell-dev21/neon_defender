from .settings import WIDTH

from .enemy import Enemy


def create_wave(level):

    enemies = []

    # Quantidade de linhas
    rows = 2

    # Quantidade de inimigos por linha
    columns = 5

    spacing_x = 85

    spacing_y = 60

    start_x = (

        WIDTH // 2

        - (
            (columns - 1)
            * spacing_x
        ) // 2
    )

    start_y = 100

    for row in range(rows):

        for col in range(columns):

            # Pequena variação na formação
            if (
                row
                + col
                + level
            ) % 7 == 0:

                continue

            x = (
                start_x
                + col * spacing_x
            )

            y = (
                start_y
                + row * spacing_y
            )

            # Define o tipo de inimigo
            if (
                row == 0
                and level >= 2
            ):

                enemy_type = 2

            elif (
                row == 1
                and level >= 1
            ):

                enemy_type = 1

            else:

                enemy_type = 0

            enemies.append(

                Enemy(

                    x,
                    y,
                    enemy_type,
                    level
                )
            )

    return enemies