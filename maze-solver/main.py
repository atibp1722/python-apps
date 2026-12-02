# import program libraries
import pygame
from random import choice

# window resolution
res = width, height = 600, 600
# pixel size
tile = 50
# rows and columns grid
cols = width // tile
rows = height // tile

# initialize pygame
pygame.init()
# frame for display components
src = pygame.display.set_mode(res)
# title and frame control
pygame.display.set_caption("DFS Based Maze Solver")
clock = pygame.time.Clock()

# class represent single game cell
class Cell:
    # initialize cpnstructor with game grid
    def __init__(self, x, y):
        self.x = x
        self.y = y
        # track game walls
        self.walls = {"top": True, "right": True, "bottom": True, "left": True}
        # cell visited or not
        self.visited = False
    # method to check current game cell
    def drawCurrentCell(self):
        # convert to pixels
        x = self.x * tile 
        y = self.y * tile
        # draw a rounded rectangle to mark as current
        pygame.draw.rect(src, pygame.Color("#BC0202"), (x + 2, y + 2, tile - 2, tile - 2), border_radius=20)
    # method to draw game cell
    def draw(self):
        # convert to game cell
        x = self.x * tile 
        y = self.y * tile
        # make cell color dark if visited
        if (self.visited):
            pygame.draw.rect(src, pygame.Color("#0B0909"), (x, y, tile, tile))
        # draw top line edge
        if (self.walls["top"]):
            pygame.draw.line(src, (0, 255, 0), (x, y), (x + tile, y), 3)
        # draw right line edge
        if (self.walls["right"]):
            pygame.draw.line(src, (0, 255, 0), (x + tile, y), (x + tile, y + tile), 3)
        # draw bottom line edge
        if (self.walls["bottom"]):
            pygame.draw.line(src, (0, 255, 0), (x + tile, y+tile), (x, y + tile), 3)
        # draw left line edge
        if (self.walls["left"]):
            pygame.draw.line(src, (0, 255, 0), (x, y + tile), (x, y), 3)
    # method to get game cell
    def checkCell(self, x, y):
        # convert row and columns to index
        find_index = lambda x, y: x + y * cols
        # check whether cell within grid
        if (x < 0 or x > cols-1 or y < 0 or y > rows-1):
            return False
        return grid_cells[find_index(x, y)]
    # method to check unvisited game cells
    def checkNeighbors(self):
        neighbors = []
        # check cells in all 4 directions
        top = self.checkCell(self.x, self.y - 1)
        right = self.checkCell(self.x + 1, self.y)
        bottom = self.checkCell(self.x, self.y + 1)
        left = self.checkCell(self.x - 1, self.y)
        # check neighbors cell whether viisted or not
        # add to list
        if (top and not top.visited):
            neighbors.append(top)
        if (right and not right.visited):
            neighbors.append(right)
        if (bottom and not bottom.visited):
            neighbors.append(bottom)
        if (left and not left.visited):
            neighbors.append(left)
        return choice(neighbors) if neighbors else False

# function to remove wall between current and next cell
def removeWalls(current, next):
    # horizontal difference
    dx = current.x - next.x
    # check whether cells horizontally next to each other
    if (dx == 1):
        # remove current left
        # remove next right
        current.walls["left"] = False
        next.walls["right"] = False
    elif (dx == -1):
        # remove current right
        # remove cuurent left
        current.walls["right"] = False
        next.walls["left"] = False
    # vertical difference
    dy = current.y - next.y
    # check whether cells vertically next to each other
    if (dy == 1):
        # remove current top
        # remove next botom
        current.walls["top"] = False
        next.walls["bottom"] = False
    elif (dy == -1):
        # remove current bottom
        # remove current top
        current.walls["bottom"] = False
        next.walls["top"] = False
    
# create cell grid
grid_cells = [Cell(col, row) for row in range(rows) for col in range(cols)]
# start at index[0, 0]
current_cell = grid_cells[0]
# initialize empty stack
stack = []

# game loop
while True:
    # game window color
    src.fill(pygame.Color("#B4E1EB"))
    # loop all events
    for event in pygame.event.get():
        # game exit
        if (event.type == pygame.QUIT):
            pygame.quit()
            exit()
    # draw cell
    [cell.draw() for cell in grid_cells]
    # mark current cell as visited
    current_cell.visited = True
    current_cell.drawCurrentCell()
    # pick unvisisted neighbor
    next_cell = current_cell.checkNeighbors()
    # check cell visited or not
    if (next_cell):
        next_cell.visited = True
        # remove wall between cells
        removeWalls(current_cell, next_cell)
        # add to stack for backtracking
        stack.append(current_cell)
        # move current cell
        current_cell = next_cell
    # dead end reached
    elif (stack):
        # visit latest cell
        current_cell = stack.pop()
    pygame.display.flip()
    clock.tick(5)
