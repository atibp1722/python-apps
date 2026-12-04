# import program libraries
import shutil
import sys

# drawing characters unicode representation
up_down = chr(9474)
left_right = chr(9472) 
down_right = chr(9484)
down_left = chr(9488)
up_right = chr(9492)
up_left = chr(9496)
up_down_right = chr(9500)
up_down_left = chr(9508)
down_left_right = chr(9516)
up_left_right = chr(9524)
cross = chr(9532)

# movement key map with their opposite direction
reverse = {"W": "S", "S": "W", "A": "D", "D": "A"}

# frozenset of active game directions
# frozenset not mutable so used here
line_chars = {
    frozenset(["W", "S"]): up_down,
    frozenset(["A", "D"]): left_right,
    frozenset(["S", "D"]): down_right,
    frozenset(["A", "S"]): down_left,
    frozenset(["W", "D"]): up_right,
    frozenset(["W", "A"]): up_left,
    frozenset(["W", "S", "D"]): up_down_right,
    frozenset(["W", "S", "A"]): up_down_left,
    frozenset(["A", "S", "D"]): down_left_right,
    frozenset(["W", "A", "D"]): up_left_right,
    frozenset(["W", "A", "S", "D"]): cross
}

# canvas height, with some spacing
cnv_height, cnv_width = shutil.get_terminal_size()
cnv_height -= 5
cnv_width -= 1 

canvas = {}
# current poistion (0, 0)
cursorX = 0
cursorY = 0
moves = []

# function to display grid
def getCanvasString(canvasData, cx, cy):
    canvasStr = ""
    # iterate in all 4 directions
    for rowNum in range(cnv_height):
        for colNum in range(cnv_width):
            # check whether cursor lies in cell
            if (colNum == cx and rowNum == cy):
                canvasStr += "#"
            else:
                # get direction
                cell = canvasData.get((colNum, rowNum))
                # convert cell to frozenset and move to empty space
                canvasStr += line_chars.get(frozenset(cell) if cell else frozenset(), " ")
        canvasStr += "\n"
    return canvasStr

# function to move the cursor
def moveCursor(cmd):
    global cursorX
    global cursorY
    if (cmd not in reverse):
        return
    moves.append(cmd)

    if not canvas:
        canvas[(cursorX, cursorY)] = {cmd, reverse[cmd]}
    canvas([cursorX, cursorY]).add(cmd)
    # cursor boundary
    if (cmd == "W" and cursorY > 0):
        cursorY -= 1
    elif (cmd == "S" and cursorY < cnv_height - 1):
        cursorY += 1
    elif (cmd == "A" and cursorX > 0):
        cursorX -= 1
    elif (cmd == "D" and cursorX < cnv_width - 1):
        cursorX += 1
    else: 
        return
    # use reverse direction so that lines meet
    canvas.setdefault((cursorX, cursorY), set()).add(reverse[cmd])