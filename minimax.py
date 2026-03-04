import random

class MINIMAX:
    def __init__(self, level=1, player=2):
        self.level = level
        self.player = player

    def random_move(self, main_board):
        empty_squares = main_board.get_empty_squares()
        idx = random.randrange(0, len(empty_squares))
        return empty_squares[idx]

    def minimax(self, board, depth, maximizing):
        # Terminalni slučajevi (kraj igre)
        case = board.final_state()
        if case == 2:  # AI pobedio → negativno
            return depth - 10, None
        elif case == 1:  # Korisnik pobedio → pozitivno
            return 10 - depth, None
        elif board.is_full():  # Nerešeno
            return 0, None

        # Maximizing player (Igrac 1 - korisnik)
        if maximizing:
            max_eval = -float('inf')
            best_move = None
            for (row, col) in board.get_empty_squares():
                board.mark_square(row, col, 1)
                eval, _ = self.minimax(board, depth + 1, False)
                board.squares[row][col] = 0
                board.marked_squares -= 1
                if eval > max_eval:
                    max_eval = eval
                    best_move = (row, col)
            return max_eval, best_move

        # Minimizing player (Igrac 2 / AI)
        else:
            min_eval = float('inf')
            best_move = None
            for (row, col) in board.get_empty_squares():
                board.mark_square(row, col, self.player)
                eval, _ = self.minimax(board, depth + 1, True)
                board.squares[row][col] = 0
                board.marked_squares -= 1
                if eval < min_eval:
                    min_eval = eval
                    best_move = (row, col)
            return min_eval, best_move

    def eval(self, main_board):
        if self.level == 0:
            eval_type = 'random'
            move = self.random_move(main_board)
        else:
            # Minimax algoritam - AI je minimizing player, počinje sa minimizing potezom
            eval_score, move = self.minimax(main_board, 0, False)
            eval_type = str(eval_score)

        if move:
            print(f'Algoritam ({eval_type}) je izabrao da obeleži kvadrat {move}')
        else:
            print('Algoritam nije naso optimalan potez')
        return move