# import program libraries
import pygame
import math
# import priority queue to pick lowest value first
from queue import PriorityQueue

# representation of nodes
color = (128, 128, 128)
# unvisited node
node_color = (255, 255, 255)
bound_color = (0, 0, 0)
# visited node
close_color = (255, 165, 0)
# end node
end_color = (0, 0, 255)
# shortestpath
path_color = (128, 0, 128)
# start node
start_color = (255, 0, 0)
open_color = (255, 255, 0)

# window dimensions
width = 600
rowcol = 70

# display window with caption
win = pygame.display.set_mode((width, width))
pygame.display.set_caption("A* Search Visualizer")

# class to represent single grid
class Node:
    # initialize constructor with grid index and size
    def __init__(self, row, col, width):
        # row and column index
        self.row = row
        self.col = col
        # x and y coordinates
        self.x = row * width
        self.y = col * width
        self.width = width
        self.color = node_color
    # method to update grid color
    def setColor(self, color):
        self.color = color
    # method to get cuurent grid color
    def getColor(self):
        return self.color
    # method to get grid position
    def getPosition(self):
        return self.row, self.col
    # method to draw on display window
    def draw(self):
        pygame.draw.rect(win, self.color, (self.x, self.y, self.width, self.width))
    # method to update neighboring nodes
    def updateNeighbors(self, grid):
        self.neighbors = []
        # check down neighbor
        if (self.row < rowcol - 1 and grid[self.row + 1][self.col].getColor() != bound_color):
            self.neighbors.append(grid[self.row + 1][self.col])
        # check up neighbor
        if (self.row > 0 and grid[self.row - 1][self.col].getColor() != bound_color):
            self.neighbors.append(grid[self.row - 1][self.col])
        # check right neighbor
        if (self.col < rowcol - 1 and grid[self.row][self.col + 1].getColor() != bound_color):
            self.neighbors.append(grid[self.row][self.col + 1])
        # check left neighbor
        if (self.col > 0 and grid[self.row][self.col - 1].getColor() != bound_color):
            self.neighbors.append(grid[self.row][self.col - 1])