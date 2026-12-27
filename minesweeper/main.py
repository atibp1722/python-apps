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
        # modify down-left neighbors only
        if (table[x + 1][y - 1] != 9):
            table[x + 1][y - 1] += 1
    return table

# function to update neighboring cells in down-right
def checkDownRight(table, x, y):
    # right and down bounds
    if (x + 1 < len(table) and y + 1 < len(table[x + 1])):
        # modify down-left neighbors only
        if (table[x + 1][y + 1] != 9):
            table[x + 1][y + 1] += 1
    return table

# function to update neighboring down cells
def checkDown(table, x, y):
    # down bounds
    if (x + 1 < len(table)):
        # modify down neighbors only
        if (table[x + 1][y] != 9):
            table[x + 1][y] += 1
    return table

# function to update neighboring cells in up-left
def checkUpLeft(table, x, y):
    # check up and left bounds
    if (x + 1 >= 0 and y - 1 >= 0):
        # modify up-left neighbors only
        if (table[x - 1][y - 1] != 9):
            table[x - 1][y - 1] += 1
    return table

# function to update neighboring cells in up-right
def checkUpRight(table, x, y):
    # check up and right bounds
    if (x + 1 >= 0 and y + 1 < len(table[x - 1])):
        # modify up-right neighbors only
        if (table[x - 1][y + 1] != 9):
            table[x - 1][y + 1] += 1
    return table

# function to update neighboring up cells
def checkUp(table, x, y):
    # check above row exists
    if (x - 1 >= 0):
        # modify up neighbors within bounds 
        if (table[x - 1][y] != 9):
            # prevent pointing to out of bound neighbors
            table[x - 1][y] += 1
    return table

# function to update neighboring left cells
def checkLeft(table, x, y):
    # bound does not go below 0
    if (y - 1 >= 0):
        # modify left neighbors only
        if (table[x - 1][y] != 9):
            table[x - 1][y] += 1
    return table

# function to update neighboring right cells
def checkRight(table, x, y):
    # bound does not go beyond row width
    if (y + 1 < len(table)):
        # modify right neighbors only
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
        return " game started..."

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
def restartGame(size, bombs):
    game(size, bombs)

# function to display game sqaure
def openGame(lst, square):
    square.visible = True
    # convert coordinates to row, col index
    i = square.x // 40
    j = square.y // 40
    # check whether row index with bound
    if (i + 1 < len(lst)):
        # check whether neighbor hidden and flag is false
        if (lst[i + 1][j].visible == False and lst[i + 1][j].flag == False):
            lst[i + 1][j].visible == True
            # check neighbor cells
            if (lst[i + 1][j].val == 0):
                # open square near the neighbor
                openGame(lst, lst[i + 1][j])
    # check whether column index with bound
    if (j + 1 < len(lst)):
        # check whether neighbor hidden and flag is false
        if (lst[i + 1][j + 1].visible == False and lst[i + 1][j + 1].flag == False):
            lst[i + 1][j + 1].visible = True
            # check diagonal neighbor cell
            if (lst[i + 1][j + 1].val == 0):
                # open square from diagonal neighbor
                openGame(lst, lst[i + 1][j + 1])
    # check whether column index with bound 
    # check game sqaure to avoid index error
    if (i + 1 < len(lst) and j - 1 >= 0):
        # check whether neighbor hidden and flag is false
        if (lst[i + 1][j - 1].visible == False and lst[i + 1][j - 1].flag == False):
            lst[i + 1][j - 1].visible = True
            # check target cell
            if (lst[i + 1][j - 1].val == 0):
                # open squares from target cell
                openGame(lst, lst[i + 1][j - 1])
    # check whether row index non-negative
    if (i - 1 >= 0):
        # check whether neighbor hidden and flag is false
        if (lst[i - 1][j].visible == False and lst[i - 1][j].flag == False):
            lst[i - 1][j].visible = True
            # check upper neighbor 
            if (lst[i - 1][j].val == 0):
                 # open sqaure from upper neighbor
                openGame(lst, lst[i - 1][j])
    # check whether column index within bound
    if (j + 1 < len(lst)):
        if (lst[i - 1][j + 1].visible == False and lst[i - 1][j + 1].flag == False):
            lst[i - 1][j + 1].visible = True
            # check top-right neighbor
            if (lst[i - 1][j + 1].val == 0):
                openGame(lst, lst[i - 1][j + 1])
    # check whether column index non-negative
    if (j - 1 >= 0):
        if (lst[i - 1][j - 1].visible == False and lst[i - 1][j - 1].flag == False):
            lst[i - 1][j - 1].visible = True
            # check top-left neighbor
            if (lst[i - 1][j - 1].val == 0):
                openGame(lst, lst[i - 1][j - 1])
    # check whether left column index non-negative
    if (j - 1 >= 0):
        if (lst[i][j - 1].visible == False and lst[i][j - 1].flag == False):
            lst[i][j - 1].visible = True
            # chekc left neighbor 
            if (lst[i][j - 1].val == 0):
                openGame(lst, lst[i][j - 1])
    # check whether right column index within bound
    if (j + 1 < len(lst)):
        if (lst[i][j + 1].visible == False and lst[i][j + 1].flag == False):
            lst[i][j + 1].visible = True
            # check right neighbor cell
            if (lst[i][j +1].val == 0):
                openGame(lst, lst[i][j + 1])

# function to run game
def game(size, bombs):
    # load images
    gray = pygame.image.load("gray.jpg")
    white = pygame.image.load("white.jpg")
    # load images representing numbers
    one = pygame.image.load("one.gif")
    two = pygame.image.load("two.gif")
    three = pygame.image.load("three.gif")
    four = pygame.image.load("four.gif")
    five = pygame.image.load("five.gif")
    six = pygame.image.load("six.gif")
    seven = pygame.image.load("seven.gif")
    eight = pygame.image.load("eight.gif")
    nine = pygame.image.load("nine.gif")
    zero = pygame.image.load("zero.gif")
    flag = pygame.image.load("flag.gif")
    # map numbers to list in order
    numbers = [zero, one, two, three, four, five, six, seven, eight, nine]
    # board data 
    c = GameBoard(mine(size, bombs))
    # game window width and height
    w = size * 40
    h = size * 40
    screen = pygame.display.set_mode((w, h))

    # empty game sqaure
    lst = [[] for i in range(size)]
    # iterate x,y coordinates
    for i in range(0, size * 40, 40):
        for j in range(0, size * 40, 40):
            # create game square
            lst[i // 40] += [GameSquare(i, j, 40, 40, c.board, (i // 40, j // 40))]
            screen.blit(gray, (i, j))

    # main game loop
    run = True
    while run:
        # check for quit event
        for event in pygame.event.get():
            if (event.type == pygame.QUIT):
                run = False
                pygame.quit()
            # check for key press
            elif (event.type == pygame.KEYDOWN):
                # 'r' key press restarts game
                if (event.key == pygame.K_r):
                    run = False
                    restartGame(size, bombs)
            # check for left mouse click
            elif (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1):
                # iterate square and row
                for i in lst:
                    for j in i:
                        r = pygame.rect.Rect(pygame.mouse.get_pos(), (1, 1))
                        # check whether click inside game sqaure
                        if (j.rect.colliderect(r)):
                            # check whether npt flagged
                            if (j.flag == False):
                                # check whether contains bomb
                                if (j.val == 9):
                                    print("Game Over...")
                                    run = False
                                j.visible = True
                                # check whether square pressed is empty
                                if (j.val == 0):
                                    # assign value and make visible
                                    openGame(lst, j)
                                    j.visible = True
            # check for left mouse click
            elif (event.type == pygame.MOUSEBUTTONDOWN and event.button == 3):
                for i in lst:
                    for j in i:
                        r = pygame.rect.Rect(pygame.mouse.get_pos(), (1, 1))
                        # check whether click inside game sqaure
                        if (j.rect.colliderect(r)):
                            # check whether flag hidden and place on square
                            if (j.visible == False):
                                if (j.flag == False):
                                    # assign flag
                                    j.flag = True
                                # check whether flag already exist
                                elif (j.flag == True):
                                    # remove flag
                                   j.flag = False
        # redraw game baord
        for i in lst:
            for j in i:
                # check whether sqaure revealed
                if (j.visible == True):
                    # draw white tile
                    screen.blit(white, (j.x, j.y))
                    # draw numbers
                    screen.blit(numbers[j.val], (j.x + 10, j.y + 10))
                # chekc whether sqaure flagged
                if (j.flag == True):
                    screen.blit(flag, (j.x + 10, j.y + 10))
                    # check whether flag hidden and not revealed
                if (j.flag == False and j.visible == False):
                    # draw gray tile
                    screen.blit(gray, (j.x, j.y))
        # count non bomb game sqaures
        cat = 0
        for i in lst:
            for j in i:
                # count visible game squares
                if (j.visible == True and j.val != 9):
                    cat += 1
            # check whether all game sqaures revealed
            if cat == size * size - bombs:
                run = False
                print("Yow Win...")
            # refresh game widow to update sqaures
            pygame.display.update()

        # iterate after main game loop finish
        for i in lst:
            # iterate all game squares
            for j in i:
                # chekc whether square contains bomb
                if (j.val == 9):
                    # show bom on game sqaure
                    screen.blit(nine, (j.x + 10, j.y + 10))
        # refresh to update sqaures with bombs
        pygame.display.update()
        # end game loop
        run = True
        while run:
            # check whether quit event triggered
            for event in pygame.event.get():
                if (event.type == pygame.QUIT):
                    run = False
                    pygame.quit()
                # check whether 'r' pressed for restarting game
                elif (event.type == pygame.KEYDOWN):
                    if (event.key == pygame.K_r):
                        run = False
                        restartGame(size, bombs)

# display messages
print("'r' to restart game")
size = int(input("Enter game table size (nxn): "))
# total game bombs
bombs = (size * size) // 7
# start game
game(size, bombs)