from random import randint

class Grid:
    def __init__(self, rows: int, columns: int) -> None:
        self.rows = rows
        self.columns = columns
        self.grid: list[list[bool]] = self.make_grid()

    def make_grid(self) -> list[list[bool]]:
        return [[False] * self.columns for _ in range(self.rows)]

    def toggle_cell(self, x: int, y: int) -> None: 
        self.grid[x][y] = not self.grid[x][y]

    def _count_neighbours(self, x: int, y: int) -> int:
        # Clamp the neighbourhood to the grid's bounds so edge/corner cells
        # don't try to read outside the grid.
        row_start, row_end = max(0, x - 1), min(len(self.grid), x + 2)
        col_start, col_end = max(0, y - 1), min(len(self.grid[0]), y + 2)
        count = 0
        for i in range(row_start, row_end):
            count += sum(self.grid[i][col_start:col_end])
        count -= self.grid[x][y]
        return count

    def _is_alive(self, x: int, y: int) -> bool:
        n = self._count_neighbours(x, y)
        if self.grid[x][y]:
            # Survival: a live cell needs 2 or 3 live neighbours to survive.
            return True if n in (2, 3) else False
        else:
            # Birth: a dead cell becomes alive with exactly 3 live neighbours.
            return True if n == 3 else False

    def step(self) -> list[list[bool]]:
        new_grid = [row[:] for row in self.grid]
        for i in range(self.rows):
            for j in range(self.columns):
                new_grid[i][j] = self._is_alive(i, j)
        self.grid = new_grid
        return self.grid

    def get_active_cells(self) -> list[tuple[int, int]]:
        active_cells = []
        for x in range(self.rows):
            for y in range(self.columns):
                if self.grid[x][y]:
                    active_cells.append((x, y))
        return active_cells

    def randomize(self) -> list[list[bool]]:
        self.grid = [[bool(randint(0,1)) for _ in range(self.columns)] for _ in range(self.rows)]
        return self.grid
        
