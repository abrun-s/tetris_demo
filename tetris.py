import pygame
import random

# Game constants
WIDTH, HEIGHT = 300, 600
BLOCK_SIZE = 30
COLUMNS = WIDTH // BLOCK_SIZE
ROWS = HEIGHT // BLOCK_SIZE
FPS = 60

# Colors
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)

# Tetromino shapes
SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 1], [1, 1]],  # O
    [[0, 1, 0], [1, 1, 1]],  # T
    [[1, 0, 0], [1, 1, 1]],  # J
    [[0, 0, 1], [1, 1, 1]],  # L
    [[1, 1, 0], [0, 1, 1]],  # S
    [[0, 1, 1], [1, 1, 0]],  # Z
]
SHAPE_COLORS = [CYAN, YELLOW, MAGENTA, BLUE, ORANGE := (255, 165, 0), GREEN, RED]

class Tetromino:
    def __init__(self, shape, color):
        self.shape = [row[:] for row in shape]
        self.color = color
        self.x = COLUMNS // 2 - len(shape[0]) // 2
        self.y = 0
        self.unbreakable = set()
        self.add_unbreakable()

    def add_unbreakable(self):
        # Randomly add 1 unbreakable block in the shape
        blocks = [(r, c) for r, row in enumerate(self.shape) for c, v in enumerate(row) if v]
        if blocks:
            r, c = random.choice(blocks)
            self.unbreakable.add((r, c))

    def rotate(self):
        self.shape = [list(row) for row in zip(*self.shape[::-1])]
        self.unbreakable = {(c, len(self.shape)-1-r) for r, c in self.unbreakable}

    def get_blocks(self):
        return [(self.y + r, self.x + c, (r, c) in self.unbreakable) for r, row in enumerate(self.shape) for c, v in enumerate(row) if v]

class Tetris:
    def __init__(self):
        self.board = [[None for _ in range(COLUMNS)] for _ in range(ROWS)]
        self.score = 0
        self.speed = 500  # ms
        self.completed_rows = 0
        self.spawn_new()
        self.game_over = False

    def spawn_new(self):
        idx = random.randrange(len(SHAPES))
        self.current = Tetromino(SHAPES[idx], SHAPE_COLORS[idx])
        if self.collision(self.current, 0, 0):
            self.game_over = True

    def collision(self, tetro, dy, dx):
        for y, x, _ in tetro.get_blocks():
            ny, nx = y + dy, x + dx
            if nx < 0 or nx >= COLUMNS or ny >= ROWS:
                return True
            if ny >= 0 and self.board[ny][nx]:
                return True
        return False

    def lock(self):
        for y, x, unbreakable in self.current.get_blocks():
            if y >= 0:
                self.board[y][x] = (self.current.color, unbreakable)
        self.clear_rows()
        self.spawn_new()

    def clear_rows(self):
        new_board = []
        cleared = 0
        for row in self.board:
            if all(cell and not cell[1] for cell in row):
                cleared += 1
            else:
                new_board.append(row)
        for _ in range(cleared):
            new_board.insert(0, [None for _ in range(COLUMNS)])
        self.board = new_board
        self.completed_rows += cleared
        if self.completed_rows // 10 > (self.completed_rows-cleared) // 10:
            self.speed = max(50, int(self.speed * 0.9))

    def move(self, dy, dx):
        if not self.collision(self.current, dy, dx):
            self.current.y += dy
            self.current.x += dx
            return True
        return False

    def rotate(self):
        old_shape = [row[:] for row in self.current.shape]
        old_unbreakable = self.current.unbreakable.copy()
        self.current.rotate()
        if self.collision(self.current, 0, 0):
            self.current.shape = old_shape
            self.current.unbreakable = old_unbreakable

    def drop(self):
        if not self.move(1, 0):
            self.lock()

    def hard_drop(self):
        while self.move(1, 0):
            pass
        self.lock()

    def update(self):
        if not self.game_over:
            self.drop()

    def draw(self, screen):
        screen.fill(BLACK)
        # Draw board
        for y in range(ROWS):
            for x in range(COLUMNS):
                cell = self.board[y][x]
                if cell:
                    color, unbreakable = cell
                    pygame.draw.rect(screen, GRAY if unbreakable else color,
                                     (x*BLOCK_SIZE, y*BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))
                    pygame.draw.rect(screen, WHITE, (x*BLOCK_SIZE, y*BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE), 1)
        # Draw current tetromino
        for y, x, unbreakable in self.current.get_blocks():
            if y >= 0:
                pygame.draw.rect(screen, GRAY if unbreakable else self.current.color,
                                 (x*BLOCK_SIZE, y*BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))
                pygame.draw.rect(screen, WHITE, (x*BLOCK_SIZE, y*BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE), 1)
        # Draw score
        font = pygame.font.SysFont(None, 36)
        score_surf = font.render(f"Rows: {self.completed_rows}", True, WHITE)
        screen.blit(score_surf, (10, 10))
        if self.game_over:
            over_surf = font.render("GAME OVER", True, RED)
            screen.blit(over_surf, (WIDTH//2-80, HEIGHT//2-20))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Tetris Demo")
    clock = pygame.time.Clock()
    game = Tetris()
    fall_event = pygame.USEREVENT + 1
    pygame.time.set_timer(fall_event, game.speed)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    game.move(0, -1)
                elif event.key == pygame.K_RIGHT:
                    game.move(0, 1)
                elif event.key == pygame.K_DOWN:
                    game.drop()
                elif event.key == pygame.K_UP:
                    game.rotate()
                elif event.key == pygame.K_SPACE:
                    game.hard_drop()
            elif event.type == fall_event:
                game.update()
                pygame.time.set_timer(fall_event, game.speed)

        game.draw(screen)
        pygame.display.flip()
        clock.tick(FPS)
    pygame.quit()

if __name__ == "__main__":
    main()
