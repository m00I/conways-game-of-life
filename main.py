# Importing libraries
import pygame
from grid import Grid
from renderer import Renderer

# Constants
WIDTH, HEIGHT = 600, 600
CELL_SIZE = 20
ROWS = HEIGHT // CELL_SIZE
COLUMNS = WIDTH // CELL_SIZE
FPS = 30
CELL_COLOR = (0, 0, 0)
BG_COLOR = (255, 255, 255)

# Initiating Pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

def main() -> None:
    # Setup 
    game = Grid(ROWS, COLUMNS)
    renderer = Renderer(screen, CELL_SIZE, WIDTH, HEIGHT, CELL_COLOR)
    
    # Variables
    running = True
    playing = False
    gen = 0
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.MOUSEBUTTONDOWN and not playing: # Creating cell
                x, y = pygame.mouse.get_pos()
                col = x // CELL_SIZE
                row = y // CELL_SIZE
                game.toggle_cell(row, col)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    playing = not playing
                if event.key == pygame.K_c:
                    game.make_grid()
                    playing = False
                    gen = 0
                if event.key == pygame.K_r and not playing:
                    game.randomize()
                    gen = 0
            
        if playing:
            game.step()
            gen += 1

        screen.fill(BG_COLOR)
        active_cells = game.get_active_cells()
        renderer.draw(active_cells)
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()

    print(f"The game ran for {gen} generation{'s' if gen != 1 else ''}.")

if __name__ == "__main__":
    main()
