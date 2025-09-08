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
        self.last_input = next(self.inputs)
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
        with pytest.raises(StopIteration):
            game = Game()
            game.play()

    captured = capsys.readouterr()

    assert "現在のスコア: 黒: 4, 白: 6" in captured.out
    assert "現在のプレイヤー: 黒" in captured.out
