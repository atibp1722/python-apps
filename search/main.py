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
# shortest path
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
        self.neighbors = []
    # method to update grid color
    def setColor(self, color):
        self.color = color
    # method to get current grid color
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
    # iterate horizontally 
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
    row = min(x // gap, rowcol - 1)
    col = min(y // gap, rowcol - 1)
    return row, col

# function reset grid
def reset(grid):
    # iterate over all rows and columns
    for row in grid:
        for node in row:
            color = node.getColor()
            # check for nodes with open, close or path color
            if (color == open_color or color == close_color or color == path_color):
                # set color to original
                node.setColor(node_color)

# function to calculate euclidean distance
def distance(pos1, pos2):
    # coordinate pairs for points
    x1, y1 = pos1
    x2, y2 = pos2
    # return sum of squared difference between points
    return math.sqrt(abs(x1 - x2) ** 2 + abs(y1 - y2) ** 2)

# function to draw node path
def reconstructPath(origin_from, current, draw):
    # continue till path reached 
    while current in origin_from:
        # move back to node 
        current = origin_from[current]
        # add path color
        current.setColor(path_color)
        draw()

# function to implement search
def aStarSearch(draw, grid, start, end):
    count = 0
    # point with lowest value
    open_set = PriorityQueue()
    # first node assigned value 0
    open_set.put((0.0, count, start))
    # fast check nodes
    open_set_hash = {start}
    # map each node for best path
    origin_from = {}
    # infinity when moving from start to every
    g_score = {node: float("inf") for row in grid for node in row}
    # start cost is 0
    g_score[start] = 0
    # estimated cost from start to each node to end
    f_score = {node: float("inf") for row in grid for node in row}
    # heuristic estimate
    f_score[start] = distance(start.getPosition(), end.getPosition())
    # continue till elements exist
    while not open_set.empty():
        # check for quit
        for event in pygame.event.get():
            if (event.type == pygame.QUIT):
                pygame.quit()
                return False
        # pop node with least priority
        current  = open_set.get()[2]
        # remove node from set
        open_set_hash.remove(current)
        # check whether target reached
        if (current == end):
            # draw shortest path
            reconstructPath(origin_from, end, draw)
            start.setColor(start_color)
            end.setColor(end_color)
            return
        # iterate ad get distance to neighbor
        for neighbor in current.neighbors:
            temp_g_score = g_score[current] + 1
            # check whether shorter path to neighbor exist
            if (temp_g_score < g_score[neighbor]):
                # update cost
                g_score[neighbor] = temp_g_score
                # update total cost using heuristic distance
                f_score[neighbor] = temp_g_score + distance(neighbor.getPosition(), end.getPosition())
                # predecessor to current node
                origin_from[neighbor] = current
                # add neighbor if not in queue
                if (neighbor not in open_set_hash):
                    count += 1
                    # push neighbor to priority queue
                    open_set.put((f_score[neighbor], count, neighbor))
                    # add neighbor to set
                    open_set_hash.add(neighbor)
                    neighbor.setColor(open_color)
        draw()
        # check whether node evaluated
        if (current != start):
            current.setColor(close_color)

# main program loop
def main():
    # continuation variable
    running = True
    usePreviously = False
    # start and end nodes
    start = None
    end = None
    # create grid
    grid = makeGrid()
    while running:
        draw(grid)
        # iterate for display window events
        for event in pygame.event.get():
            # quit display window
            if (event.type == pygame.QUIT):
                # exit program loop
                pygame.quit()
                return
            if (not running):
                break
            # check left mouse button click
            if (pygame.mouse.get_pressed()[0]):
                position = pygame.mouse.get_pos()
                # convert to [row, col] index
                row, col = getClickPosition(position)
                node = grid[row][col]
                # set start node
                if (start is None and node != end and node != start):
                    node.setColor(start_color)
                    start = node
                # set end node
                elif (end is None and node != start and node != end):
                    node.setColor(end_color)
                    end = node
                elif (node != start and node != end):
                    node.setColor(bound_color)
            # right mouse click to reset
            elif (pygame.mouse.get_pressed()[2]):
                position = pygame.mouse.get_pos()
                row, col = getClickPosition(position)
                node = grid[row][col]
                node.setColor(node_color)
                # clear start node
                if (node == start):
                    start = None
                # clear end node
                elif (node == end):
                    end = None
            # check for key press
            elif (event.type == pygame.KEYDOWN):
                # run search if start and end nodes defined
                if (event.key == pygame.K_SPACE and start and end):
                    # clear previous
                    if usePreviously:
                        reset(grid)
                    # update with valid neighbors for each node
                    for row in grid:
                        for node in row:
                            node.updateNeighbors(grid)
                    # implement and mark search on grid
                    complete = aStarSearch(lambda: draw(grid), grid, start, end)
                    # save result
                    # prevent error caused by mouse and key press when window already closed
                    if (complete is False):
                        return
                    usePreviously = True
                # clear window when c pressed
                elif (event.key == pygame.K_c):
                    usePreviously = False
                    start = None
                    end = None
                    grid = makeGrid()
    pygame.quit()

main()