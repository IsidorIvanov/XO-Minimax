import numpy as np
import pygame
from promenljive import *


class Board:
    def __init__(self):
        # Inicijalizacija matrice 3x3 sa nulama
        self.squares = np.zeros((ROWS, COLS))
        self.marked_squares = 0

    def final_state(self, show=False, screen=None):
        """
        Vraća 0 ako je nerešeno, 1 ako je igrač 1 pobedio, 2 ako je igrač 2 pobedio.
        Ako igra još traje, vraća -1.
        """
        # Provera vertikalnih pobeda
        for col in range(COLS):
            if self.squares[0][col] == self.squares[1][col] == self.squares[2][col] != 0:
                if show and screen:
                    WIN_LINE_COLOR = CIRCLE_COLOR if self.squares[0][col] == 2 else CROSS_COLOR
                    pygame.draw.line(screen, WIN_LINE_COLOR, (col * SQSIZE + SQSIZE // 2, 0),
                                     (col * SQSIZE + SQSIZE // 2, HEIGHT), LINE_WIDTH)
                return self.squares[0][col]

        # Provera horizontalnih pobeda
        for row in range(ROWS):
            if self.squares[row][0] == self.squares[row][1] == self.squares[row][2] != 0:
                if show and screen:
                    WIN_LINE_COLOR = CIRCLE_COLOR if self.squares[row][0] == 2 else CROSS_COLOR
                    pygame.draw.line(screen, WIN_LINE_COLOR, (0, row * SQSIZE + SQSIZE // 2),
                                     (WIDTH, row * SQSIZE + SQSIZE // 2), LINE_WIDTH)
                return self.squares[row][0]

        # Provera dijagonalnih pobeda
        if self.squares[0][0] == self.squares[1][1] == self.squares[2][2] != 0:
            if show and screen:
                WIN_LINE_COLOR = CIRCLE_COLOR if self.squares[0][0] == 2 else CROSS_COLOR
                pygame.draw.line(screen, WIN_LINE_COLOR, (0, 0), (WIDTH, HEIGHT), LINE_WIDTH)
            return self.squares[0][0]

        if self.squares[0][2] == self.squares[1][1] == self.squares[2][0] != 0:
            if show and screen:
                WIN_LINE_COLOR = CIRCLE_COLOR if self.squares[0][2] == 2 else CROSS_COLOR
                pygame.draw.line(screen, WIN_LINE_COLOR, (WIDTH, 0), (0, HEIGHT), LINE_WIDTH)
            return self.squares[0][2]

        # Provera za nerešeno (popunjena tabla)
        if self.is_full():
            return 0

        # Igra i dalje traje
        return -1

    def mark_square(self, row, col, player):
        if row < 0 or row >= ROWS or col < 0 or col >= COLS:
            return False
        if not self.empty_square(row, col):
            return False
        self.squares[row][col] = player
        self.marked_squares += 1
        return True

    def empty_square(self, row, col):
        if row < 0 or row >= ROWS or col < 0 or col >= COLS:
            return False
        return self.squares[row][col] == 0

    def get_empty_squares(self):
        empty_squares = []
        for i in range(ROWS):
            for j in range(COLS):
                if self.empty_square(i, j):
                    empty_squares.append((i, j))
        return empty_squares

    def is_full(self):
        return self.marked_squares == ROWS * COLS

    def is_empty(self):
        return self.marked_squares == 0