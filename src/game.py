# This file will contain the game logic.
from src.board import Board
from src.ai import AIPlayer

class Game:
    """
    Represents the Othello game logic and flow.
    """
    def __init__(self):
        """
        Initializes the game with a new board and sets the starting player.
        """
        self.board = Board()
        self.current_player = Board.BLACK
        self.game_over = False
        self.pass_count = 0 # To track consecutive passes
        self.ai_player = AIPlayer()
        self.ai_color = Board.WHITE # AI plays as White

    def _handle_game_over(self):
        """
        Handles the game over logic, including displaying scores and winner.
        """
        black_score, white_score = self.board.get_score()
        print("ゲーム終了！")
        print(f"黒: {black_score}, 白: {white_score}")
        if black_score > white_score:
            print("黒の勝ち！")
        elif white_score > black_score:
            print("白の勝ち！")
        else:
            print("引き分けです！")
        self.game_over = True # Ensure game_over is set to True

    def _switch_player(self):
        """
        Switches the current player.
        """
        self.current_player = Board.WHITE if self.current_player == Board.BLACK else Board.BLACK

    def _get_player_input(self):
        """
        Gets valid move input from the current player.
        """
        while True:
            try:
                move_str = input(f"{'黒' if self.current_player == Board.BLACK else '白'}のターン (a1-h8): ").lower()
                col_char = move_str[0]
                row_char = move_str[1]

                col = ord(col_char) - ord('a')
                row = int(row_char) - 1

                if not (0 <= row < 8 and 0 <= col < 8):
                    print("無効な入力です。a1-h8の範囲で入力してください。")
                    continue
                
                # For now, we assume the move is valid.
                # Actual validation will be done by checking get_valid_moves. 
                return row, col
            except (IndexError, ValueError):
                print("無効な入力です。例: c4")

    def play(self):
        """
        Main game loop.
        """
        while not self.game_over:
            if self.board.is_game_over():
                self._handle_game_over()
                return
            self.board.display()
            
            # Display current player and score
            black_score, white_score = self.board.get_score()
            print(f"現在のスコア: 黒: {black_score}, 白: {white_score}")
            print(f"現在のプレイヤー: {'黒' if self.current_player == Board.BLACK else '白'}")

            valid_moves = self.board.get_valid_moves(self.current_player)

            if not valid_moves:
                print(f"{'黒' if self.current_player == Board.BLACK else '白'}はパスです。")
                self.pass_count += 1
                if self.pass_count >= 2:
                    self.game_over = True
                if self.game_over:
                    self._handle_game_over()
                    return # Exit the play loop if game is over
                self._switch_player()
            else:
                self.pass_count = 0 # Reset pass count
                
                if self.current_player == self.ai_color:
                    print(f"AI ({'黒' if self.current_player == Board.BLACK else '白'}) のターンです...")
                    move = self.ai_player.get_best_move(self.board, self.current_player, depth=4)
                    if move:
                        row, col = move
                        print(f"AIは {chr(ord('a') + col)}{row + 1} に打ちました。")
                    else:
                        print("AIは有効な手を見つけられませんでした。パスします。")
                        self._switch_player()
                        continue
                else:
                    row, col = self._get_player_input()
                
                # Validate the move (for human player, AI move is assumed valid)
                if self.current_player != self.ai_color and (row, col) not in valid_moves:
                    print("その手は無効です。有効な手を入力してください。")
                    continue # Ask for input again

                self.board.make_move(row, col, self.current_player)
                self._switch_player()
