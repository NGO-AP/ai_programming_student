"""
Oefening: TicTacToe met Minimax & Alpha-Beta
==============================================
"""
import copy
import random


class TicTacToe:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.computer_plays_random = False

    def possible_moves(self):
        """Geef lijst van (rij, kolom)-tupels van lege velden."""
        return [(r, c) for r in range(3) for c in range(3) if self.board[r][c] == ' ']

    def is_valid_move(self, x, y):
        border = len(self.board)
        return 0 <= x < border and 0 <= y < border and self.board[x][y] == ' '

    def make_move(self, x, y, player):
        if not self.is_valid_move(x, y):
            print("Dat is geen geldige zet.")
            return False
        else: 
            self.board[x][y] = player
            return True

    def undo_move(self, x, y):
        self.board[x][y] = ' '

    def check_winner(self):
        dimension = len(self.board)
        axes = [row for row in self.board]

        axes.append([self.board[i][i] for i in range(dimension)])
        axes.append([self.board[dimension-1-i][i] for i in range(dimension)])

        cols = []
        for i in range(dimension):
            col = []
            for j in range(dimension):
                col.append(self.board[j][i])
            cols.append(col)

        axes = axes + cols

        for ax in axes:
            if ax == ['X', 'X', 'X']: return 'X'
            if ax == ['O', 'O', 'O']: return 'O'

        return None

    def is_draw(self):
        return len(self.possible_moves()) == 0 and not self.check_winner()

    def minimax(self, depth, is_maximizing, alpha=-float('inf'), beta=float('inf'), computer_is_random=False):
        if self.check_winner() == 'X': return 1
        if self.check_winner() == 'O': return -1
        if self.is_draw(): return 0
        if depth == 0: return 0

        if is_maximizing and not computer_is_random:
            best = -float('inf')
            for r, c in self.possible_moves():
                self.make_move(r, c, 'X')
                best = max(best, self.minimax(depth=depth - 1, is_maximizing=False, alpha=alpha, beta=beta, computer_is_random=True))
                alpha = max(best, alpha)
                self.undo_move(r, c)
                if beta <= alpha:
                    break
            return best
        elif is_maximizing and computer_is_random:
            total_score = 0
            for r, c in self.possible_moves():
                self.make_move(r, c, 'X')
                total_score += self.minimax(depth= depth-1, is_maximizing=False, alpha=alpha, beta=beta, computer_is_random=False)
                self.undo_move(r, c)
            return total_score / len(self.possible_moves())
        else:
            best = float('inf')
            for r, c in self.possible_moves():
                self.make_move(r, c, 'O')
                best = min(best, self.minimax(depth=depth - 1, is_maximizing=True, alpha=alpha, beta=beta, computer_is_random=computer_is_random))
                beta = min(best, beta)
                self.undo_move(r, c)
                if beta <= alpha:
                    break
            return best

    def find_best_move(self):
        if self.computer_plays_random:
            moves = self.possible_moves()
            return random.choice(moves)
        best_score = -float('inf')
        best_move = None
        for r, c in self.possible_moves():
            self.make_move(r, c, 'X')
            score = self.minimax(depth=9, is_maximizing=False, computer_is_random=False)
            if best_score < score:
                best_score = score
                best_move = (r, c)
            self.undo_move(r, c)
        return best_move

    def print_board(self):
        horizontal_line = "+---+---+---+"
        print(horizontal_line)
        for row in self.board:
            print("| {} | {} | {} |".format(row[0], row[1], row[2]))
            print(horizontal_line)

    def play(self):
        current_player = 'X'
        while True:
            self.print_board()
            if current_player == 'X':
                print("Computer denkt na ...")
                r, c = self.find_best_move()
                self.make_move(r, c, 'X')
                self.computer_plays_random = not self.computer_plays_random
                current_player = 'O'
            else:
                r, c = -1, -1
                while not self.make_move(r, c, 'O'):
                    print("Geef een geldige rij en kolom in:")
                    r = int(input("Geef de rij in (0-2): "))
                    c = int(input("Geef de kolom in (0-2): "))
                current_player = 'X'
            winner = self.check_winner()
            if winner or self.is_draw():
                if winner == 'X': print("De computer is gewonnen!")
                if winner == 'O': print("Je bent gewonnen!")
                if self.is_draw(): print("Gelijkspel!")
                self.print_board()
                break

if __name__ == "__main__":
    game = TicTacToe()
    game.play()