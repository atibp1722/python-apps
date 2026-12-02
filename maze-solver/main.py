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
    # method to draw game cell
    def draw(self):
        # convert to game cell
        self.x = self.x * tile 
        self.y = self.y * tile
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
    pygame.display.flip()
    clock.tick(30)
