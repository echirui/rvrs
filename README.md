# Othello AI Project

A command-line Othello (Reversi) game where a human player competes against an AI.

## File Structure

```
/
├── src/
│   ├── __init__.py
│   ├── main.py      # Main game loop and user interaction
│   ├── game.py      # Core game logic
│   ├── board.py     # Game board representation and operations
│   └── ai.py        # AI player logic
├── tests/
│   ├── __init__.py
│   ├── test_game.py
│   ├── test_board.py
│   └── test_ai.py
├── .gitignore
├── README.md
└── GEMINI.md
```

## How to Run

To start the game, run the following command:

```bash
python src/main.py
```

## How to Test

To run the test suite, use pytest:

```bash
pytest
```