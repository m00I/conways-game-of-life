import pygame

class Renderer:
    def __init__(
        self,
        screen: pygame.Surface,
        cell_size: int,
        width: int,
        height: int,
        color: tuple[int, int, int]
    ) -> None:
        self.screen = screen
        self.cell_size = cell_size
        self.width = width
        self.height = height 
        self.rows = height // cell_size
        self.columns = width // cell_size
        self.color = color

    def _draw_grid(self) -> None:
        for row in range(self.rows):
            pygame.draw.line(self.screen, self.color, (0, row * self.cell_size), (self.width, row * self.cell_size))
        for col in range(self.columns):    
            pygame.draw.line(self.screen, self.color, (col * self.cell_size, 0), (col * self.cell_size, self.height))

    def _draw_cells(self, active_cells: list[tuple[int, int]]) -> None:
        for row, col in active_cells:
            rect = (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
            pygame.draw.rect(self.screen, self.color, rect)
       
    def draw(self, active_cells: list[tuple[int, int]]) -> None:
        self._draw_grid()
        self._draw_cells(active_cells)

