# Tests for the game logic.
import pytest
from src.game import Game
from src.board import Board # To check board instance and constants
from unittest.mock import patch # For mocking input and board methods

def test_game_initialization():
    """
    Tests that the Game class is initialized correctly.
    """
    game = Game()
    assert isinstance(game.board, Board)
    assert game.current_player == Board.BLACK
    assert game.game_over == False

@patch('src.board.Board.is_game_over', return_value=True)
@patch('src.board.Board.get_score', return_value=(32, 32))
@patch('src.board.Board.display') # Mock display to avoid actual printing
def test_game_play_ends_immediately(mock_display, mock_get_score, mock_is_game_over, capsys):
    """
    Tests that the game play loop terminates immediately if the game is already over.
    """
    game = Game()
    game.play() # Call the play method

    

    # Assert that get_score was called
    mock_get_score.assert_called_once()

    # Capture output and check for game over message and draw
    captured = capsys.readouterr()
    assert "ゲーム終了！" in captured.out
    assert "引き分けです！" in captured.out
    assert "黒: 32, 白: 32" in captured.out

@patch('src.board.Board.display')
@patch('src.board.Board.get_valid_moves', side_effect=[[(3, 2)], [(3, 2)], []]) # First call returns a move, second returns empty (game over)
@patch('builtins.input', side_effect=['invalid', 'c4']) # Simulate player input
@patch('src.board.Board.make_move')
@patch('src.board.Board.is_game_over', side_effect=[False, True]) # Game not over, then over
@patch('src.board.Board.get_score', return_value=(4, 1)) # Score after move
def test_game_play_single_turn(mock_get_score, mock_is_game_over, mock_make_move, mock_input, mock_get_valid_moves, mock_display, capsys):
    """
    Tests that the game play loop handles a single turn correctly.
    """
    game = Game()
    game.play()

    # Assert that display was called
    mock_display.assert_called()

    # Assert that get_valid_moves was called for the current player
    mock_get_valid_moves.assert_called_with(Board.BLACK)

    # Assert that input was called
    mock_input.assert_called()

    # Assert that make_move was called with the correct arguments
    mock_make_move.assert_called_once_with(3, 2, Board.BLACK)

    # Assert that is_game_over was called
    mock_is_game_over.assert_called() # Called twice: once in loop, once after move

    # Assert that get_score was called
    mock_get_score.assert_called()

    # Assert that the game ends and score is displayed
    captured = capsys.readouterr()
    assert "ゲーム終了！" in captured.out
    assert "黒: 4, 白: 1" in captured.out
    assert "黒の勝ち！" in captured.out