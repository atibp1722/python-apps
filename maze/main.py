from collections import deque

# game maze
game_maze = [
    "#####################",
    "#S                  #",
    "# ### ###### ########",
    "# #       #         #",
    "# # ## ## # #########",
    "# # #   # #       # #",
    "# # # # # ### ### ###",
    "# # # # #       # # #",
    "# # # # ###  ## # # #",
    "# # # #         #   #",
    "# # # # #### ########",
    "# #                G#",
    "#####################"
]

# game moves in dictionary
game_moves = {
    # move up
    "w": (-1, 0),
    # move left
    "a": (0, -1),
    # move down
    "s": (1, 0),
    # move right
    "d": (0, 1)
}

# function to iterate over each row
def find(char):
    for r, row in enumerate(game_maze):
        # check character exists in row
        if (char in row):
            return (r, row.index(char))

# function to solve game maze
def solveMaze(start, goal, solverBFS):
    # game cells to traverse
    todo = deque([start]) if solverBFS else [start]
    # store traversed cells
    parent = {start: None}
    # keep running as long there are unvisited nodes
    while todo:
        # pop from index 0 or pop from end (BFS, DFS) respectively
        current = todo.popleft() if solverBFS else todo.pop()
        if (current == goal):
            break
        # check all rows and columns
        for dr, dc in game_moves.values():
            # neigboring coordinate
            nxt = (current[0] + dr, current[1] + dc)
            # move if neigbor not visited yet
            if (game_maze[nxt[0]][nxt[1]] != "#" and nxt not in parent):
                # record current cell
                parent[nxt] = current
                # cell to be visited add
                todo.append(nxt)
    # moves
    path = []
    # move backward till none reached
    while current:
        path.append(current)
        current = parent[current]
    # reverse path
    return path[::-1]

def show(player, path=()):
    # iterate each row in game maze
    for r, row in enumerate(game_maze):
        line = ""
        for c, ch in enumerate(row):
            # player current position
            if ((r, c) == player):
                line += "@"
            elif ((r, c) in path and ch == " "):
                # visited 
                line += "*"
            else:
                # keep original
                line += ch
        print(line)

# game start and end points
start, goal = find("S"), find("G")
player = start
# game loop
while True:
    show(player)
    key = input("\nMove [w, a, s, d], b=BFS, f=DFS, q=Quit:\n").lower()
    if (key == "q"):
        break
    # solver if player is unable to solve
    if (key in ("b", "f")):
        path = solveMaze(player, goal, solverBFS=(key == "b"))
        print(f"\nPath found in: {len(path) - 1} steps")
        show(player, path)
        input("\nPress enter...\n")
    # game moves
    elif (key in game_moves):
        r, c = player[0] + game_moves[key][0], player[1] + game_moves[key][1]
        # move only on empty space
        # update position
        if (game_maze[r][c] != "#"):
            player = (r, c)
        # player reach goal
        if (player == goal):
            show(player)
            print("\nYou win!!!")
            break