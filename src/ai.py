# This file will contain the AI logic.
from src.board import Board

class AIPlayer:
    def __init__(self):
        pass

    def get_best_move(self, board, player, depth):
        valid_moves = board.get_valid_moves(player)

        if not valid_moves:
            return None

        best_score = -float('inf') # AI is always maximizing its own score
        best_move = None

        alpha = -float('inf')
        beta = float('inf')

        for move in valid_moves:
            flipped_pieces = board.make_move(move[0], move[1], player)
            if not flipped_pieces: # Invalid move, should not happen if valid_moves is correct
                continue

            # The minimax call should be for the opponent's turn
            # Pass the original AI player to minimax for consistent evaluation
            score = self._minimax(board, self._get_opponent(player), depth - 1, alpha, beta, original_ai_player=player)
            board.undo_move(move[0], move[1], player, flipped_pieces)

            if score > best_score: # AI is maximizing
                best_score = score
                best_move = move
            alpha = max(alpha, best_score) # Alpha update for maximizing player (AI)

        return best_move

    def _minimax(self, board, player, depth, alpha, beta, original_ai_player):
        if depth == 0 or board.is_game_over():
            return self._evaluate_board(board, original_ai_player) # Evaluate from original AI's perspective

        valid_moves = board.get_valid_moves(player)

        if not valid_moves:
            # If no valid moves, current player passes. Evaluate for opponent.
            return self._minimax(board, self._get_opponent(player), depth - 1, alpha, beta, original_ai_player)

        # Determine if current 'player' in minimax is the maximizing or minimizing player
        # based on the original_ai_player
        is_maximizing_player = (player == original_ai_player)

        if is_maximizing_player:
            max_score = -float('inf') # Initialize max_score
            for move in valid_moves:
                flipped_pieces = board.make_move(move[0], move[1], player)
                if not flipped_pieces:
                    continue
                score = self._minimax(board, self._get_opponent(player), depth - 1, alpha, beta, original_ai_player)
                max_score = max(max_score, score)
                board.undo_move(move[0], move[1], player, flipped_pieces)
                if max_score >= beta:
                    break
                alpha = max(alpha, max_score)
            return max_score
        else: # Minimizing player
            min_score = float('inf') # Initialize min_score
            for move in valid_moves:
                flipped_pieces = board.make_move(move[0], move[1], player)
                if not flipped_pieces:
                    continue
                score = self._minimax(board, self._get_opponent(player), depth - 1, alpha, beta, original_ai_player)
                min_score = min(min_score, score)
                board.undo_move(move[0], move[1], player, flipped_pieces)
                if min_score <= alpha:
                    break
                beta = min(beta, min_score)
            return min_score

    def _evaluate_board(self, board, ai_player_color):
        # Piece difference
        ai_score = board.get_score()[0] if ai_player_color == Board.BLACK else board.get_score()[1]
        opponent_score = board.get_score()[1] if ai_player_color == Board.BLACK else board.get_score()[0]
        score = ai_score - opponent_score

        # Mobility (number of valid moves for the current player)
        ai_mobility = len(board.get_valid_moves(ai_player_color))
        opponent_mobility = len(board.get_valid_moves(self._get_opponent(ai_player_color)))
        score += (ai_mobility - opponent_mobility) * 5 # Mobility is important, so give it a weight

        # Corner control
        corners = [(0, 0), (0, 7), (7, 0), (7, 7)]
        for r, c in corners:
            if board.board[r][c] == ai_player_color:
                score += 20 # Corners are very valuable
            elif board.board[r][c] == self._get_opponent(ai_player_color):
                score -= 20

        return score

    def _get_opponent(self, player):
        return Board.WHITE if player == Board.BLACK else Board.BLACK