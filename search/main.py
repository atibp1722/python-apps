# import program libraries
import pygame
import math
# import priority queue to pick lowest value first
from queue import PriorityQueue

# representation of nodes
default_color = (128, 128, 128)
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

# function to make grid
def makeGrid():
    grid = []
    # node dimension
    nodeWidth = width // rowcol
    # iterate each row
    for row in range(rowcol):
        # append current row
        grid.append([])
        # iterate each column
        for col in range(rowcol):
            # create new node
            node = Node(row, col, nodeWidth)
            # append node to list
            grid[row].append(node)
    return grid

# function to draw grid
def drawGrid():
    gap = width // rowcol
    # iterate horizontal;y 
    for row in range(rowcol):
        # draw left to right line
        pygame.draw.line(win, default_color, (0, row * gap), (width, row * gap))
        # iterate vertically
        for col in range(rowcol):
            # draw up to down line
            pygame.draw.line(win, default_color, (col * gap, 0), (col * gap, width))

# function to draw window frame
def draw(grid):
    win.fill(node_color)
    # iterate each row and column
    for row in grid:
        for node in row:
            # draw node
            node.draw()
    drawGrid()
    pygame.display.update()

# function to convert (x, y) into [row, col]
def getClickPosition(position):
    gap = width // rowcol
    # get x and y
    x, y = position
    # convert to row and column index
    row = x // gap
    col = y // gap
    return row, col
