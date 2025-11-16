from grid_visualizer import GridVisualizer

class Maze():
    def __init__(self, grid):
        self.grid = grid
        
    def get_cell_value(self, cell):
        row = cell[0]
        col = cell[1]
        return self.grid[row][col]
    
    def is_part_of_path(self, cell, path):
        pass
        
    def list_eligible_neighbors(self, cell, path):
        candidates = [
            (cell[0], cell[1] - 1),
            (cell[0] + 1, cell[1]),
            (cell[0], cell[1] + 1),
            (cell[0] + 1, cell[1])
        ]
        
        return [c for c in candidates if not self.get_cell_value(c) and not self.is_part_of_path(c, path)]
        
    def backtrack(self, cell=(0, 0), path=[]):
        eligible_neighbors = self.list_eligible_neighbors(cell, path)

def my_pathfinding(grid):
    return [(1, 1), (2, 2), (3, 3), (4, 4)]

if __name__ == "__main__":
    viz = GridVisualizer(size=10, pathfinding_func=my_pathfinding)
    viz.show()