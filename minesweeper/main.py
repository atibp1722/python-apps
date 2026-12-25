from random import randint
# game library
import pygame
pygame.init()

# function to make grid with bombs
def mine(n, bombs):
    # make game table
    table = makeTable(n)
    # put bombs in random places
    table = addBombs(table, bombs)
    # update cells with no bombs
    table = changeTable(table)
    return table

# function to create list
def makeTable(n):
    # build game rows
    return [[0] * n for i in range(n)]

# function put bombs in random places
def addBombs(table, bombs):
    for i in range(bombs):
        isBomb = False
        # continue till no bomb cell chosen 
        while not isBomb:
            # coordinates of cell to mark with bomb
            x = randint(0, len(table) -1)
            y = randint(0, len(table) -1)
            # check whether cell has bomb
            if (table[x][y] != 9):
                # marks cell
                table[x][y] = 9
                isBomb = True
    return table

# function to update cells with no bomb
def changeTable(table):
    # iterate all row and column index
    for x in range(len(table)):
        for y in range(len(table[x])):
            # neighboring cells when bomb in cell
            if (table[x][y] == 9):
                # update cell in down-left direction
                table = checkDownLeft(table, x, y)
                # update cell in down-right direction
                table = checkDownRight(table, x, y)
                # update cell in down direction
                table = checkDown(table, x, y)
                # update cell in up-left direction
                table = checkUpLeft(table, x, y)
                # update cell in up-right direction
                table = checkUpRight(table, x, y)
                # update cell in up direction
                table = checkUp(table, x, y)
                # update cell in left direction
                table = checkLeft(table, x, y)
                # update cell in right direction
                table = checkRight(table, x, y)
    return table

# function to update neighboring cells in down-left
def checkDownLeft(table, x, y):
    # check row bound
    if (x + 1 < len(table[x]) and y - 1 >= 0):
        # avoid overlapping cell with bomb
        if (table[x + 1][y - 1] != 9):
            table[x + 1][y - 1] += 1
    return table

# function to update neighboring cells in down-right
def checkDownRight(table, x, y):
    # right and down bounds
    if (x + 1 < len(table[0]) and y + 1 < len(table)):
        if (table[x + 1][y - 1] != 9):
            table[x + 1][y - 1] += 1
    return table

# function to update neighboring down cells
def checkDown(table, x, y):
    # down bounds
    if (x + 1 < len(table[0]) and y - 1 >= 0):
        if (table[x + 1][y - 1] != 9):
            table[x + 1][y - 1] += 1
    return table

# function to update neighboring cells in up-left
def checkUpLeft(table, x, y):
    # check up and left bounds
    if (x + 1 >= 0 and y - 1 >= 0):
        if (table[x + 1][y - 1] != 9):
            table[x + 1][y - 1] += 1
    return table

# function to update neighboring cells in up-right
def checkUpRight(table, x, y):
    # check up and right bounds
    if (x + 1 >= 0 and y + 1 < len(table)):
        if (table[x - 1][y + 1] != 9):
            table[x - 1][y + 1] += 1
    return table

# function to update neighboring up cells
def checkUp(table, x, y):
    # check aove row exists
    if (x - 1 >= 0):
        if (table[x + 1][y - 1] != 9):
            table[x + 1][y - 1] += 1
    return table

# function to update neighboring left cells
def checkLeft(table, x, y):
    # bound does not go below 0
    if (y - 1 >= 0):
        if (table[x][y - 1] != 9):
            table[x][y - 1] += 1
    return table

# function to update neighboring right cells
def checkRight(table, x, y):
    # bound does not go beyond row width
    if (y + 1 < len(table)):
        if (table[x][y + 1] != 9):
            table[x][y + 1] += 1
    return table

# function to print rows
def pr(table):
    for i in table:
        print(i)

# class for game board
class GameBoard:
    # intialize constructor wtih board
    def __init__(self, board):
        self.board = board
    # interactive game board
    def __repr__(self):
        pr(self.board)

# class for single game sqaure
class GameSquare:
    # intialize constrcutor
    def __init__(self, x, y, w, h, board, ij):
        # draw individual rectangle for game
        self.rect = pygame.rect.Rect(x, y, w, h)
        # row and column
        i, j = ij
        # game values
        self.val = board[i][j]
        # x and y coordinates
        self.x = x
        self.y = y
        # game sqaure showing or not
        self.visible = False
        self.flag = False

# functino to restart game
def restartGame():
    pass