# Tests for the AI.
import pytest
from src.ai import AIPlayer
from src.board import Board
from unittest.mock import MagicMock, patch

def _create_mock_board_with_score(score=(0,0), is_game_over=False):
    mock_board = MagicMock(spec=Board)
    mock_board.get_score.return_value = score
    mock_board.is_game_over.return_value = is_game_over
    # Add a dummy board attribute for evaluation function
    mock_board.board = [[None for _ in range(8)] for _ in range(8)]
    return mock_board

def test_ai_player_class_exists():
    """
    Tests that the AIPlayer class exists and can be instantiated.
    """
    ai_player = AIPlayer()
    assert isinstance(ai_player, AIPlayer)

def test_get_best_move_method_exists():
    """
    Tests that the AIPlayer has a get_best_move method.
    """
    ai_player = AIPlayer()
    # We don't need to call it, just check if it's callable
    assert callable(getattr(ai_player, 'get_best_move', None))

def test_get_best_move_returns_a_valid_move():
    """
    Tests that get_best_move returns a valid move from the board.
    """
    ai_player = AIPlayer()
    mock_board = _create_mock_board_with_score()
    mock_board.get_valid_moves.return_value = [(0, 0), (1, 1), (2, 2)]
    
    # Mock the board returned by make_move
    def make_move_side_effect(row, col, player):
        new_mock_board = _create_mock_board_with_score(score=(1, 1))
        return new_mock_board
    mock_board.make_move.side_effect = make_move_side_effect
    
    player = Board.BLACK
    depth = 1
    
    best_move = ai_player.get_best_move(mock_board, player, depth)
    
    assert best_move in [(0, 0), (1, 1), (2, 2)]

def test_get_best_move_chooses_optimal_move_simple_scenario():
    """
    Tests that get_best_move chooses the optimal move in a simple scenario.
    """
    ai_player = AIPlayer()
    mock_board = _create_mock_board_with_score()
    
    # Scenario: AI (BLACK) has two valid moves: (0,0) and (1,1)
    mock_board.get_valid_moves.return_value = [(0, 0), (1, 1)]
    
    player = Board.BLACK
    depth = 1 # Only look one move ahead

    with patch.object(ai_player, '_evaluate_board') as mock_evaluate_board:
        def evaluate_side_effect(board, ai_player_color):
            # Simulate the scores based on the expected outcome of moves
            # This assumes the board state passed to evaluate_board corresponds to the move
            # In a real scenario, you might inspect the board mock more deeply
            if board.get_score() == (10, 5): # This is a placeholder, actual board state would be more complex
                return 10 - 5 # AI: 10, Opponent: 5
            elif board.get_score() == (20, 5):
                return 20 - 5 # AI: 20, Opponent: 5
            return 0 # Default

        mock_evaluate_board.side_effect = evaluate_side_effect

        # Mock make_move to return a dummy value (e.g., a list of flipped pieces)
        # and to update the score of the mock_board for _evaluate_board to pick up
        def make_move_side_effect(row, col, player):
            if (row, col) == (0, 0):
                mock_board.get_score.return_value = (10, 5)
            elif (row, col) == (1, 1):
                mock_board.get_score.return_value = (20, 5)
            return [(0,0)] # Return dummy flipped pieces

        mock_board.make_move.side_effect = make_move_side_effect

        # Mock undo_move to reset the score
        def undo_move_side_effect(row, col, player, flipped_pieces):
            mock_board.get_score.return_value = (0,0) # Reset to initial score
        mock_board.undo_move.side_effect = undo_move_side_effect

        best_move = ai_player.get_best_move(mock_board, player, depth)

    assert best_move == (1, 1) # AI should choose the move that leads to score 20
    mock_board.make_move.assert_any_call(0, 0, player)
    mock_board.make_move.assert_any_call(1, 1, player)

