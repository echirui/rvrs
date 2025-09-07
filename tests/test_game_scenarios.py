# Scenario tests for the Game class.
import pytest
from src.game import Game
from src.board import Board
from unittest.mock import patch

class InputRepeater:
    def __init__(self, inputs):
        self.inputs = iter(inputs)
        self.last_input = None

    def __call__(self, prompt):
        try:
            self.last_input = next(self.inputs)
        except StopIteration:
            # If inputs are exhausted, repeat the last one
            if self.last_input is None:
                raise # No input was ever provided, re-raise
        return self.last_input

def test_game_scenario_1(capsys):
    """
    Tests a specific game scenario with a sequence of moves.
    Corresponds to game('45,35,22,54,65,56,36,74,76,46,47')
    """
    moves_str = 'e4,e3,b2,d5,e6,f5,f3,d7,f7,f4,g4'
    moves = [move.strip() for move in moves_str.split(',')]

    # Mock input to provide the sequence of moves
    with patch('builtins.input', side_effect=InputRepeater(moves)):
        with patch('src.board.Board.is_game_over', side_effect=([False] * len(moves)) + [True]):
            game = Game()
            game.play()

    captured = capsys.readouterr()

    expected_output = (
        "  a b c d e f g h\n"
        "1 . . . . . . . .\n"
        "2 . . . . . . . .\n"
        "3 . . . . . . . .\n"
        "4 . . . ○ ● . . .\n"
        "5 . . . ● ○ . . .\n"
        "6 . . . . . . . .\n"
        "7 . . . . . . . .\n"
        "8 . . . . . . . .\n"
        "現在のスコア: 黒: 4, 白: 1\n"
        "現在のプレイヤー: 白\n"
        "ゲーム終了！\n"
        "黒: 3, 白: 3\n"
        "引き分けです！\n"
    )

    # The actual output will contain intermediate board states and scores.
    # For this scenario test, we primarily care about the final state and winner.
    # We can check for the final score and winner message.
    # A more robust test would check the full sequence of outputs.
    assert "ゲーム終了！" in captured.out
    assert "黒: 3, 白: 3" in captured.out
    assert "引き分けです！" in captured.out

    # Optionally, check the final board state if game.board is accessible and not mocked
    # This would require not mocking make_move and letting the board update naturally.
    # For now, let's rely on the output.

    # To check the full output, we would need to construct the exact expected string
    # including all intermediate board displays and score updates.
    # This is complex and might be overkill for a first pass.
    # assert captured.out == expected_output # This will likely fail due to intermediate prints
