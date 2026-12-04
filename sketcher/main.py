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
cnv_rows, cnv_cols = shutil.get_terminal_size()
cnv_height = max(10, cnv_rows - 5)
cnv_width = max(10, cnv_cols - 1) 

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
    nxtX, nxtY = cursorX, cursorY
    # cursor boundary
    if (cmd == "W" and cursorY > 0):
        nxtY -= 1
    elif (cmd == "S" and cursorY < cnv_height - 1):
        nxtY += 1
    elif (cmd == "A" and cursorX > 0):
        nxtX -= 1
    elif (cmd == "D" and cursorX < cnv_width - 1):
        nxtX += 1
    else: 
        return
    moves.append(cmd)
    # use reverse direction so that lines meet
    canvas.setdefault((cursorX, cursorY), set()).add(cmd)
    cursorX, cursorY = nxtX, nxtY
    canvas.setdefault((cursorX, cursorY), set()).add(reverse[cmd])

# indefinitely running game loop
while True:
    # show the canvas grid with cursor at (0, 0)
    print(getCanvasString(canvas, cursorX, cursorY))
    print("[W, A, S, D] to move, H for help, C to clear, F to save, RUN <moves> or QUIT")
    user_input = input("> ").upper()
    # when user wants to quit
    if (user_input == "QUIT"):
        print("Exiting app now...")
        sys.exit()
    # user wants to see help options
    elif (user_input == "H"):
        print("[W, A, S, D] moves the cursor.")
        print("Type direction string and use RUN to auto draw.")
        print("F saves the drawing.")
        input("Press enter to continue...")
    # user wants to clear canvas
    elif (user_input == "C"):
        # reset canvas with cursor
        canvas = {}
        moves.append("C")
    # save user entered commands to a file
    elif (user_input == "F"):
        # try block for file handling
        try:
            print("Type file name to save: ").strip()
            if not filename:
                print("Filename canot be empty.")
                continue
            # add file extension
            if (not filename.endswith(".txt")):
                filename += ".txt"
            # open file and write the user entered commands
            with open(filename, "w", encoding="utf-8") as file:
                file.write("".join(moves) + "\n")
                file.write(getCanvasString(canvas, None, None))
        # catch any errors
        except Exception as e:
            print(f"Sorry, not able to save file. {e}")
    # user wants to execute bulk commands
    elif (user_input.startswith("RUN ")):
        # ignore first 4 values
        for cmd in user_input[4:]:
            moveCursor(cmd)
        continue
    # single direction move instance
    else:
        for cmd in user_input:
            moveCursor(cmd)