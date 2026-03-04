import pygame
from board import Board
from minimax import MINIMAX
from promenljive import *


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('XO - Minimax AI')
screen.fill(BG_COLOR)


def draw_lines():

    # Horizontalne linije
    pygame.draw.line(screen, LINE_COLOR, (0, SQSIZE), (WIDTH, SQSIZE), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (0, 2 * SQSIZE), (WIDTH, 2 * SQSIZE), LINE_WIDTH)

    # Vertikalne linije
    pygame.draw.line(screen, LINE_COLOR, (SQSIZE, 0), (SQSIZE, HEIGHT), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (2 * SQSIZE, 0), (2 * SQSIZE, HEIGHT), LINE_WIDTH)


def draw_figures(board):
    for row in range(ROWS):
        for col in range(COLS):
            if board.squares[row][col] == 2:
                # Crtanje O (AI)
                pygame.draw.circle(screen, CIRCLE_COLOR,
                                  (int(col * SQSIZE + SQSIZE // 2), int(row * SQSIZE + SQSIZE // 2)),
                                  RADIUS, CIRCLE_WIDHT)
            elif board.squares[row][col] == 1:
                # Crtanje X (Korisnik)
                pygame.draw.line(screen, CROSS_COLOR,
                               (col * SQSIZE + OFFSET, row * SQSIZE + SQSIZE - OFFSET),
                               (col * SQSIZE + SQSIZE - OFFSET, row * SQSIZE + OFFSET),
                               CROSS_WIDHT)
                pygame.draw.line(screen, CROSS_COLOR,
                               (col * SQSIZE + OFFSET, row * SQSIZE + OFFSET),
                               (col * SQSIZE + SQSIZE - OFFSET, row * SQSIZE - OFFSET + SQSIZE),
                               CROSS_WIDHT)


def draw_game_end_message(winner):
    # Poluprovidna pozadina
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 150))
    screen.blit(overlay, (0, 0))

    # Prozorčić u centru
    box_width = 400
    box_height = 200
    box_x = (WIDTH - box_width) // 2
    box_y = (HEIGHT - box_height) // 2
    pygame.draw.rect(screen, (40, 40, 40), (box_x, box_y, box_width, box_height), border_radius=15)
    pygame.draw.rect(screen, (255, 255, 255), (box_x, box_y, box_width, box_height), 3, border_radius=15)

    if winner == 1:
        message = "POBEDIO SI!"
        color = CROSS_COLOR
    elif winner == 2:
        message = "AI JE POBEDIO!"
        color = CIRCLE_COLOR
    else:
        message = "NEREŠENO!"
        color = (200, 200, 200)

    # Glavna poruka
    font_big = pygame.font.Font(None, 64)
    text = font_big.render(message, True, color)
    text_rect = text.get_rect(center=(WIDTH // 2, box_y + 70))
    screen.blit(text, text_rect)

    # Instrukcije
    font_small = pygame.font.Font(None, 32)
    restart_text = font_small.render("R - Nova igra    Q - Izlaz", True, (200, 200, 200))
    restart_rect = restart_text.get_rect(center=(WIDTH // 2, box_y + 150))
    screen.blit(restart_text, restart_rect)


def get_row_col_from_mouse(pos):
    """Pronalazi red i kolonu iz pozicije miša"""
    x, y = pos
    row = y // SQSIZE
    col = x // SQSIZE

    # Validacija granica
    if row < 0 or row >= ROWS or col < 0 or col >= COLS:
        return None, None

    return row, col


def play_game():
    board = Board()
    ai = MINIMAX(level=1, player=2)
    game_over = False
    current_player = 1
    ai_thinking = False
    winner = None
    draw_lines()

    print("Korisnik igra X (1), AI igra O (2)")
    print("Kliknite na polje da odigrate potez")
    print("Pritisnite R da resetujete igru")
    print("Pritisnite Q da izađete iz igre")
    clock = pygame.time.Clock()
    while True:
        # Ograničavanje FPS-a za fluidnost
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            # Korisnik igra
            if event.type == pygame.MOUSEBUTTONDOWN and current_player == 1 and not game_over:
                mouseX = event.pos[0]
                mouseY = event.pos[1]
                row, col = get_row_col_from_mouse((mouseX, mouseY))

                if row is not None and col is not None:
                    # Pokušaj da postavi X
                    if board.mark_square(row, col, 1):
                        print(f"Korisnik je odigrao: ({row}, {col})")
                        current_player = 2
                        ai_thinking = False
                    else:
                        print(f"Polje ({row}, {col}) je već zauzeto ili nevažeće!")

            # Resetovanje igre
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    print("IGRA JE RESETOVANA")
                    board = Board()
                    game_over = False
                    current_player = 1
                    ai_thinking = False
                    winner = None
                    screen.fill(BG_COLOR)
                    draw_lines()

                if event.key == pygame.K_q:
                    pygame.quit()
                    return

        # AI igra - bez čekanja, direktno
        if current_player == 2 and not game_over and not ai_thinking:
            ai_thinking = True

            # Proveri da li je igra već završena pre AI poteza
            final = board.final_state()
            if final != -1:
                winner = final
                game_over = True
            else:
                # AI pronalazi optimalan potez
                move = ai.eval(board)
                if move:
                    row, col = move
                    board.mark_square(row, col, 2)
                    print(f"AI je odigrao: ({row}, {col})")
                    current_player = 1

        # Crtanje
        draw_figures(board)

        # Provera stanja igre
        final = board.final_state()
        if final != -1 and not game_over:
            winner = final
            game_over = True

        # Prikaz prozorčića sa porukom - uvek ispred table
        if game_over and winner is not None:
            draw_game_end_message(winner)

        pygame.display.update()





