# Tests for the board.
import pytest
from src.board import Board
import numpy as np

def test_board_initialization():
    """
    Tests that the board is initialized with the correct starting position.
    """
    board = Board()
    # Test board dimensions
    assert len(board.board) == 8
    for row in board.board:
        assert len(row) == 8

    # Test center pieces for standard Othello setup
    assert board.board[3][3] == Board.WHITE  # d4
    assert board.board[3][4] == Board.BLACK  # e4
    assert board.board[4][3] == Board.BLACK  # d5
    assert board.board[4][4] == Board.WHITE  # e5

    # Test that other squares are empty
    empty_squares = 0
    for r in range(8):
        for c in range(8):
            if r in [3, 4] and c in [3, 4]:
                continue
            if board.board[r][c] == Board.EMPTY:
                empty_squares += 1
    assert empty_squares == 60

def test_board_display(capsys):
    """
    Tests that the board display method prints the board correctly.
    """
    board = Board()
    board.display()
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
    )

    assert captured.out == expected_output

def test_get_valid_moves_initial_board():
    """
    Tests that get_valid_moves returns the correct moves for the initial board.
    """
    board = Board()

    # Expected valid moves for BLACK on initial board
    # c4 (2,3), d3 (3,2), e6 (5,4), f5 (4,5)
    expected_black_moves = sorted([(2, 3), (3, 2), (5, 4), (4, 5)])

    # Expected valid moves for WHITE on initial board
    # c5 (4,2), d6 (5,3), e3 (2,4), f4 (3,5)
    expected_white_moves = sorted([(4, 2), (5, 3), (2, 4), (3, 5)])

    black_moves = sorted(board.get_valid_moves(Board.BLACK))
    white_moves = sorted(board.get_valid_moves(Board.WHITE))

    assert black_moves == expected_black_moves
    assert white_moves == expected_white_moves

    def test_make_move_basic_flip():
        """
        Tests that make_move correctly places a piece and flips opponent's pieces.
        """
        board = Board()
        
        # Make a move for BLACK at (2,3) which is c4
        # This should flip the WHITE piece at (3,3) (d4)
        flipped_pieces = board.make_move(2, 3, Board.BLACK) # c4

        # Expected board state after the move
        expected_grid = np.full((8, 8), Board.EMPTY)
        expected_grid[2][3] = Board.BLACK # c4
        expected_grid[3][3] = Board.BLACK # d4 (flipped)
        expected_grid[3][4] = Board.BLACK # e4 (original)
        expected_grid[4][3] = Board.BLACK # d5 (original)
        expected_grid[4][4] = Board.WHITE # e5 (original)

        # Assert the board state
        assert np.array_equal(board.board, expected_grid)
        assert len(flipped_pieces) > 0 # Ensure some pieces were flipped


def test_get_score_initial_board():
    """
    Tests that get_score returns the correct score for the initial board.
    """
    board = Board()
    black_score, white_score = board.get_score()
    assert black_score == 2
    assert white_score == 2

    def test_get_score_after_move():
        """
        Tests that get_score returns the correct score after a move.
        """
        board = Board()
        board.make_move(2, 3, Board.BLACK) # c4
        black_score, white_score = board.get_score()
        # After BLACK plays c4, d4 flips to BLACK.
        # Board: c4(B), d4(B), e4(B), d5(B), e5(W)
        # Expected: BLACK = 4, WHITE = 1
        assert black_score == 4
        assert white_score == 1

def test_is_game_over_initial_board():
    """
    Tests that is_game_over returns False for the initial board.
    """
    board = Board()
    assert board.is_game_over() == False

def test_is_game_over_full_board():
    """
    Tests that is_game_over returns True when the board is full. This test assumes that a full board means no more moves are possible.
    """
    board = Board()
    # Fill the board with black pieces
    board.board = np.full((8, 8), Board.BLACK)
    assert board.is_game_over() == True

def test_is_game_over_no_valid_moves():
    """
    Tests that is_game_over returns True when neither player has valid moves.
    """
    board = Board()
    # Create a custom board state where no valid moves exist for either player
    # For simplicity, let's create a board where only one empty spot remains, and no valid moves can be made to it.
    # This is a simplified scenario to test the condition of no valid moves.
    board.board = np.full((8, 8), Board.BLACK) # Start with full black board
    board.board[0][0] = Board.EMPTY # Create one empty spot
    # In this specific scenario, there are no valid moves for either player.
    assert board.is_game_over() == True