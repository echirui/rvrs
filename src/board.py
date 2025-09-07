import numpy as np

class Board:
    """
    Represents the game board for Othello.
    """ 
    EMPTY = "EMPTY"
    BLACK = "BLACK"
    WHITE = "WHITE"

    def __init__(self):
        """
        Initializes the board with an 8x8 grid and the starting pieces.
        """
        self.grid = np.full((8, 8), Board.EMPTY)
        # Standard Othello setup
        self.grid[3][3] = Board.WHITE  # d4
        self.grid[3][4] = Board.BLACK  # e4
        self.grid[4][3] = Board.BLACK  # d5
        self.grid[4][4] = Board.WHITE  # e5

    def display(self):
        """
        Prints the board to the console in a human-readable format.
        """
        output_lines = []
        output_lines.append("  a b c d e f g h")
        for i, row in enumerate(self.grid):
            row_list = [str(i + 1)]
            for piece in row:
                if piece == Board.BLACK:
                    row_list.append("●")
                elif piece == Board.WHITE:
                    row_list.append("○")
                else:
                    row_list.append(".")
            output_lines.append(" ".join(row_list))
        
        final_output = "\n".join(output_lines) + "\n"
        print(final_output, end="")

    def _check_direction(self, r, c, dr, dc, player):
        """
        Helper method to check if a move is valid in a given direction.
        Returns True if a flip is possible, False otherwise.
        """
        return len(self._get_flips(r, c, dr, dc, player)) > 0

    def _get_flips(self, r, c, dr, dc, player):
        """
        Helper method to get the list of pieces to flip in a given direction.
        Returns a list of (row, col) tuples of pieces to flip. Assumes (r,c) is the position of the new piece.
        """
        opponent = Board.BLACK if player == Board.WHITE else Board.WHITE
        flips = []
        
        r_curr, c_curr = r + dr, c + dc
        
        while 0 <= r_curr < 8 and 0 <= c_curr < 8 and self.grid[r_curr][c_curr] == opponent:
            flips.append((r_curr, c_curr))
            r_curr += dr
            c_curr += dc
        
        if 0 <= r_curr < 8 and 0 <= c_curr < 8 and self.grid[r_curr][c_curr] == player:
            return flips
        else:
            return []

    def get_valid_moves(self, player):
        """
        Returns a list of all valid moves (row, col) for the given player.
        """
        valid_moves = []
        
        for r in range(8):
            for c in range(8):
                if self.grid[r][c] == Board.EMPTY:
                    # Check all 8 directions
                    for dr in [-1, 0, 1]:
                        for dc in [-1, 0, 1]:
                            if dr == 0 and dc == 0:
                                continue # Skip current position
                            
                            if self._check_direction(r, c, dr, dc, player):
                                valid_moves.append((r, c))
                                break # Found a valid direction, no need to check others for this square
        return sorted(list(set(valid_moves))) # Use set to remove duplicates, then sort

    def make_move(self, r, c, player):
        """
        Places a piece at (r, c) for the given player and flips opponent's pieces.
        Assumes the move is valid.
        """
        self.grid[r][c] = player
        
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                
                flips = self._get_flips(r, c, dr, dc, player)
                for r_flip, c_flip in flips:
                    self.grid[r_flip][c_flip] = player

    def get_score(self):
        """
        Returns the current score (number of black pieces, number of white pieces).
        """
        black_count = np.count_nonzero(self.grid == Board.BLACK)
        white_count = np.count_nonzero(self.grid == Board.WHITE)
        return black_count, white_count

    def is_game_over(self):
        """
        Checks if the game is over.
        The game is over if the board is full or if neither player has valid moves.
        """
        # Condition 1: Board is full
        if np.count_nonzero(self.grid == Board.EMPTY) == 0:
            return True

        # Condition 2: Neither player has valid moves
        if not self.get_valid_moves(Board.BLACK) and not self.get_valid_moves(Board.WHITE):
            return True
            
        return False