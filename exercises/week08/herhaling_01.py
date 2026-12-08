
import colorama
import art
import random
import copy

class Othello():
    def __init__(self) -> None:
        self.board = [[" " for _ in range(8)] for _ in range(8)]
        self.initialize_board()
        self.player = 'X'

    def print_colored_board(self):
        # voor de mensen die het iets fancier willen
        colorama.init()
        for row in self.board:
            colored_row = [colorama.Fore.GREEN + cell + colorama.Fore.RESET if cell == "X" else colorama.Fore.RED + cell + colorama.Fore.RESET if cell == "O" else cell for cell in row]
            print(" ".join(colored_row))

    def print_board(self):
            horizontal_line = "+---+---+---+---+---+---+---+---+"
            print(horizontal_line)
            for row in self.board:
                print("| {} | {} | {} | {} | {} | {} | {} | {} |".format(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7]))
                print(horizontal_line)

    def initialize_board(self):
        # Create ASCII art
        ascii_art = art.text2art("Othello")
        print(ascii_art)

        # dit creërt de startpositie
        self.board[3][3] = self.board[4][4] = "O"
        self.board[3][4] = self.board[4][3] = "X"

    def is_valid_move(self, row, col, player):
        if self.board[row][col] != " ":
            return False

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
        # in alle richtingen rond het punt kijken
        for dr, dc in directions:
            r, c = row, col
            r += dr
            c += dc
            if not (0 <= r < 8) or not (0 <= c < 8):
                continue
            # als de steen in deze richting van de tegenspeler is, checken of er ergens verder een eigen steen ligt
            if self.board[r][c] == self.opponent():
                r += dr
                c += dc
                while (0 <= r < 8) and (0 <= c < 8):
                    # de reeks is onderbroken, geen goede plaats om te leggen
                    if self.board[r][c] == " ":
                        break
                    # hier ligt een eigen steen
                    if self.board[r][c] == player:
                        return True
                    r += dr
                    c += dc
        return False

    def opponent(self):
        if self.player == "X":
            return "O"
        else:
            return "X"
        
    def change_player(self):
        print('changed_player')
        self.player = self.opponent()

    def make_move(self, row, col, player):
        if self.is_valid_move(row, col, player):
            directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
            #steen leggen
            self.board[row][col] = player

            #en alle tussenliggende stenen omdraaien
            for dr, dc in directions:
                r, c = row, col
                r += dr
                c += dc
                while (0 <= r < 8) and (0 <= c < 8):
                    if self.board[r][c] == " ":
                        break
                    # steen van eigen kleur
                    if self.board[r][c] == player:
                        #achterwaarts teruglopen en stenen omdraaien
                        while (r != row) or (c != col):
                            r -= dr
                            c -= dc
                            self.board[r][c] = player
                        break
                    r += dr
                    c += dc
        # je zou ook hier change_player kunnen doen ipv op lijn circa 127

    def count_pieces(self):
        x_count = sum(row.count("X") for row in self.board)
        o_count = sum(row.count("O") for row in self.board)
        return x_count, o_count

    def get_possible_moves(self, player):
        original_player = self.player
        self.player = player
        dimension = len(self.board)
        moves = [(r, c) for r in range(dimension) for c in range(dimension) if self.is_valid_move(r, c, player)]
        self.player = original_player
        return moves

    def random_move(self):
        moves = self.get_possible_moves(self.player)
        return random.choice(moves)

    def evaluate(self, player):
        opp = 'X' if player == 'O' else 'O'
        x_count, o_count = self.count_pieces()
        my_pieces = x_count if opp == 'O' else o_count
        opp_pieces = o_count if opp == 'O' else x_count
        difference = my_pieces - opp_pieces
        mobility = len(self.get_possible_moves(player)) - len(self.get_possible_moves(opp))
        return difference + (mobility * 2)

    def minimax(self, depth, is_maximizing, current_player, ai_player):
        if depth == 0 or (not self.get_possible_moves('X') and not self.get_possible_moves('O')): return self.evaluate(ai_player)

        moves = self.get_possible_moves(current_player)

        next_player = 'O' if current_player == 'X' else 'X'

        if not moves:
            return self.minimax(depth, not is_maximizing, next_player, ai_player)

        if is_maximizing:
            best = -float('inf')
            for r, c in moves:
                original_board = copy.deepcopy(self.board)
                self.make_move(r, c, current_player)
                best = max(best, self.minimax(depth=depth-1, is_maximizing=False, current_player=next_player, ai_player=ai_player))
                self.board = original_board
            return best
        else:
            best = float('inf')
            for r, c in moves:
                original_board = copy.deepcopy(self.board)
                self.make_move(r, c, current_player)
                best = min(best, self.minimax(depth=depth-1, is_maximizing=True, current_player=next_player, ai_player=ai_player))
                self.board = original_board
            return best

    def best_move(self, depth):
        best_score = -float('inf')
        best_move = None

        moves = self.get_possible_moves(self.player)

        if not moves: return None

        for r, c in moves:
            original_board = copy.deepcopy(self.board)
            self.make_move(r, c, self.player)
            score = self.minimax(depth=depth-1, is_maximizing=False, current_player=self.opponent(), ai_player=self.player)
            self.board = original_board
            if score > best_score:
                best_score = score
                best_move = (r, c)

        return best_move


def play():
    game = Othello()

    while True:
        game.print_board()
        x_count, o_count = game.count_pieces()
        print(f"X: {x_count}, O: {o_count}")

        if not any(game.is_valid_move(row, col, game.player) for row in range(8) for col in range(8)):
            print("Geen geldige zetten meer voor de huidige speler.")
            game.change_player()
            if not any(game.is_valid_move(row, col, game.player) for row in range(8) for col in range(8)):
                print("Geen enkele geldige zet meer. Game over.")
                x_count, o_count = game.count_pieces()
                if x_count > o_count:
                    print("X wint!")
                elif x_count < o_count:
                    print("O wint!")
                else:
                    print("Gelijkstand!")
                break

        while True:
            try:
                if game.player == 'X':
                    print("De computer (X) denkt na...")
                    move = game.best_move(depth=3)
                    row, col = move
                    game.make_move(row, col, 'X')
                    print(f"Computer kiest: {row} {col}")
                    break
                if game.player == 'O':
                    print("Speler " + game.player + ", kies een zet.")
                    row, col = map(int, input("Enter je zet (rij SPATIE kolom): ").split())
                    if game.is_valid_move(row, col, game.player):
                        game.make_move(row, col, game.player)
                        break
                    else:
                        print("Ongeldige input.")
            except ValueError:
                print("Ongeldige input. Geef twee getallen in zoals 0 0 voor het item helemaal linksbovenaan.")

        game.change_player()

if __name__ == "__main__":
    play()


import random

class MontyHallGame:
    def __init__(self):
        self.doors = ['geit', 'geit', 'auto']
        random.shuffle(self.doors)
        self.player_choice = None
        self.host_reveals = None

    def choose_door(self, door_number):
        # Kies 0 1 of 2
        if door_number in [0,1,2]: self.player_choice = door_number

    def host_reveal(self):
        # De host geeft een deur met een geit vrij
        goats = []
        for i in range(len(self.doors)):
            if self.doors[i] == 'geit' and i != self.player_choice: goats.append(i)
        self.host_reveals = random.choice(goats)

    def switch_choice(self):
        # Speler wisselt van keuze
        for i in range(len(self.doors)):
            if i != self.player_choice and i != self.host_reveals:
                self.player_choice = i
                break

    def is_player_winner(self):
        # terminale check
        return self.doors[self.player_choice] == 'auto'

    def play_game(self, switch=False):
        # simulatie
        self.choose_door(random.randint(0, 2))
        self.host_reveal()
        if switch:
            self.switch_choice()
        return self.is_player_winner()
    
def test():
    # voorbeeld gebruik
    game = MontyHallGame()
    game.choose_door(1)
    print("Initiële keuze:", game.doors[game.player_choice])
    game.host_reveal()
    print("Host geeft valse deur vrij:", game.doors[game.host_reveals])
    game.switch_choice()
    print("Speler wisselt:", game.doors[game.player_choice])
    print("Speler wint:", game.play_game(switch=True))
    
def expectimax_simulation(switch, num_simulations = 10000):
    total_wins = 0
    #TODO
    for _ in range(num_simulations):
        game = MontyHallGame()
        won = game.play_game(switch=switch)
        total_wins += won
    return (total_wins / num_simulations) * 100

    
def compare():
    # Bereken percentage winst - print het resultaat
    print(f"Winstpercentage met wisselen: {expectimax_simulation(True):.2f}%")
    print(f"Winstpercentage zonder wisselen: {expectimax_simulation(False):.2f}%")

if __name__ == "__main__":
    #test()
    compare()

