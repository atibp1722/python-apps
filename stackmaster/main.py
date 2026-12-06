# porgram libraries
import pygame, sys, random
# initialize pygame
pygame.init()

# game window height and width
height = 500
width = 500
display = pygame.display.set_mode((height, width))
clock = pygame.time.Clock()

# game colors
background_clr = (23, 32, 42)
white = (236, 240, 241)
# game brick colors
colors = [(120, 40, 31), (148, 49, 38), (176, 58, 46), (203, 67, 53), (231, 76, 60), (236, 112, 99), (241, 148, 138), (245, 183, 177), (250, 219, 216), (253, 237, 236),
        (254, 249, 231), (252, 243, 207), (249, 231, 159), (247, 220, 111), (244, 208, 63), (241, 196, 15), (212, 172, 13), (183, 149, 11), (154, 125, 10), (125, 102, 8),
        (126, 81, 9), (156, 100, 12), (185, 119, 14), (202, 111, 30), (214, 137, 16), (243, 156, 18), (245, 176, 65), (248, 196, 113),(250, 215, 160), (253, 235, 208), (254, 245, 231),
        (232, 246, 243), (162, 217, 206), (162, 217, 206),
        (115, 198, 182), (69, 179, 157), (22, 160, 133),
        (19, 141, 117), (17, 122, 101), (14, 102, 85),
        (11, 83, 69),
        (21, 67, 96), (26, 82, 118), (31, 97, 141),
        (36, 113, 163), (41, 128, 185), (84, 153, 199),
        (127, 179, 213), (169, 204, 227), (212, 230, 241),
        (234, 242, 248),
        (251, 238, 230), (246, 221, 204), (237, 187, 153),
        (229, 152, 102), (220, 118, 51), (211, 84, 0),
        (186, 74, 0), (160, 64, 0), (135, 54, 0),
        (110, 44, 0)
    ]
# track current color
colorIndex = 0

# game brick height and width
brickH = 10
brickW = 100
# game score and speed
score = 0
speed = 3

# class for single game brick
class Brick:
    # initialize constructor with parameters
    def __init__(self, x, y, color, speed):
        self.x = x
        self.y = y
        self.w = brickW
        self.h = brickH
        self.color = color
        self.speed = speed
    # method to draw game brick
    def draw(self):
        pygame.draw.rect(display, self.color, (self.x, self.y, self.w, self.h))
    # method to move game brick on screen
    def move(self):
        # move horizontally
        self.x += self.speed
        # if reach right edge reverse direction
        if (self.x + self.w >= width):
            # keep inside game window boundary
            self.x = width - self.w
            self.speed = -abs(self.speed)
        # if reach left edge reverse direction
        elif (self.x <= 0):
            self.x = 0
            self.speed = abs(self.speed)

# class to manage entire game stack
class GameStack:
    # initialize constructor
    def __init__(self):
        global colorIndex
        self.stack = []
        self.initSize = 1
        # iterate to create game stack from bottom
        for i in range(self.initSize):
            if (colorIndex >= len(colors)):
                colorIndex = 0
            newBrick = Brick(width / 2 - brickW / 2, height - (i + 1) * brickH, colors[colorIndex], 0)
            # assign next color to brick
            colorIndex += 1
            # add brick to stack
            self.stack.append(newBrick)
    # method to show all bricks on stack
    def show(self):
        for i in range(self.initSize):
            self.stack[i].draw()
    # method to move brick
    def move(self):
        for i in range(self.initSize):
            self.stack[i].move()
    # method to add new brick on top of exisitng brick
    def addNewBrick(self):
        global colorIndex, speed
        if (colorIndex >= len(colors)):
            colorIndex = 0
        y = self.peek().y
        # game spped based on score
        if (score > 50):
            speed += 0
        elif (score > 0 and score%5 == 0):
            speed += 1
        # uniform speed change
        start_x = 0 if random.choice([True, False]) else width - brickW
        move_speed = speed if start_x == 0 else -speed
        newBrick = Brick(start_x, y - brickH, colors[colorIndex], move_speed)
        # move to next color
        # increase brick count
        colorIndex += 1
        self.initSize += 1
        # add new brick to stack
        self.stack.append(newBrick)
    # method to show top brick
    def peek(self):
        return self.stack[self.initSize - 1]
    # method to push bricks to stack
    def pushToStack(self):
        global brickW, score
        # old and new game brick
        b = self.stack[self.initSize - 2]
        b2 = self.stack[self.initSize - 1]
        # brick lies on left and overlap left edge
        if (b2.x <= b.x and not (b2.x + b2.w < b.x)):
            # align new block with old 
            b2.w = self.stack[self.initSize - 1].x + self.stack[self.initSize - 1].w - b.x
            self.stack[self.initSize - 1].x = b.x
            # clamp so width not esceeded
            if (self.stack[self.initSize - 1].w > b.w):
                self.stack[self.initSize - 1].w  = b.w
            # new brick in position
            self.stack[self.initSize - 1].speed = 0
            score += 1
        # brick left edge lies on horizontal span
        elif (b.x <= b2.x <= b.x + b.w):
            # trim exceeding and stop movement
            self.stack[self.initSize - 1].w = b.x + b.w - b2.x
            b2.speed = 0
            score += 1
        # game is over
        else:
            gameOver()
            return False
        # make space for new bricks
        for i in range(self.initSize):
            self.stack[i].y += brickH
        brickW = self.stack[self.initSize - 1].w
        return True

# function for game over display
def gameOver():
    # game over loop
    over = True
    # related text and frame
    font = pygame.font.SysFont("Arial", 60)
    text = font.render("Game Over!!", True, white)
    textRect = text.get_rect()
    textRect.center = (width / 2, height / 2 - 80)
    # game over loop 
    while over:
        # events on game ove screen
        for event in pygame.event.get():
            # quit close window
            if (event.type == pygame.QUIT):
                close()
            # q quits game
            if (event.type == pygame.KEYDOWN):
                if (event.key == pygame.K_q):
                    close()
                # r restarst game
                if (event.key == pygame.K_r):
                    over = False
            if (event.type == pygame.MOUSEBUTTONDOWN):
                over = False
        # game over text display
        display.blit(text, textRect)
        pygame.display.update()
        clock.tick()

# function to display current game score
def showScore():
    font = pygame.font.SysFont("Arial", 30)
    text = font.render("Score: " + str(score), True, white)
    display.blit(text, (10, 10))

# function to close game and exit window
def close():
    pygame.quit()
    sys.exit()

# function for gameplay loop
def gameLoop():
    global brickW, brickH, score, colorIndex, speed
    # set game variables
    playing = True
    brickH = 10
    brickW = 100
    colorIndex = 0
    speed = 3
    score = 0
    # create object of game stack
    # call method to add new game brick
    gmStk = GameStack()
    gmStk.addNewBrick()
    # gameplay loop
    while playing:
        for event in pygame.event.get():
            if (event.type == pygame.QUIT):
                close()
            if (event.type == pygame.KEYDOWN):
                if (event.key == pygame.K_q):
                    close()
                if (event.key == pygame.K_r):
                    playing = False
            # place game brick 
            # new game brick created
            if (event.type == pygame.MOUSEBUTTONDOWN):
                if (gmStk.pushToStack()):
                    gmStk.addNewBrick()
                else: 
                    playing = False
        # game display
        display.fill(background_clr)
        # move and show brick
        gmStk.move()
        gmStk.show()
        showScore()
        # refresh game screen 
        pygame.display.update()
        clock.tick(60)

gameLoop()