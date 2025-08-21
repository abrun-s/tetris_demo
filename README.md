# Tetris Demo

A simple Tetris-like game built with Python and Pygame.

## Features
- Classic Tetris gameplay: control falling shapes with arrow keys
- Randomly adds unbreakable blocks inside falling shapes
- Completed rows disappear
- After every 10 completed rows, the falling speed increases by 10%

## Controls
- **Left Arrow**: Move shape left
- **Right Arrow**: Move shape right
- **Down Arrow**: Soft drop (move shape down)
- **Up Arrow**: Rotate shape
- **Space**: Hard drop (instantly drop shape)

## Requirements
- Python 3
- Pygame

## Setup
1. Install Python 3 and pip
2. (Recommended) Create and activate a virtual environment:
   ```sh
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

## Run the Game
```sh
python tetris.py
```

## License
MIT
