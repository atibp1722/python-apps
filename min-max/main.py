import sys

# game winning combos
def checkWinner(board, player):
    win = [
        (0, 1, 2), (3, 4 , 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    # winning symbol on each game row 
    for a, b, c in win:
        # check for three in a row
        if (board[x] == player and board[b] == player and board[c] == player):
            return True
    return False

# function to check game board full
def isBoardFull(board):
    return " " not in board

# function to print game board
def printBoard(board):
    print(f"\n {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f"\n {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f"\n {board[6]} | {board[7]} | {board[8]} \n")

# function for minmax algorithm
def minMax(board, isMaximizing):
    # check for win conditions
    if (checkWinner(board, "O")):
        return 1
    if (checkWinner(board, "X")):
        return -1
    if (isBoardFull(board)):
        return 0
    # maximizing to be used by AI
    if (isMaximizing):
        high_score = -1000
        # iterate each cell
        for i in range(9):
            # check empty spaces and put AI player symbol
            if (board[i] == " "):
                board[i] = "O"
                # player response
                score = minMax(board, False)
                board[i] = " "
                # keep best score
                high_score = max(score, high_score)
        return high_score
    # maximizing to be used by player
    else:
        # track lowest score
        high_score = 1000
        for i in range(9):
            # place player symbol on empty space
            if (board[i] == " "):
                board[i] = "X"
                score = minMax(board, True)
                board[i] = " "
                # keep worst score
                high_score = min(score, high_score)
        return high_score

# function to best minmax moves 
def getBestMove(board):
    high_score = -1000
    move = -1
    for i in range(9):
        # check empty spaces
        if (board[i] == " "):
                board[i] = "O"
                # AI move
                score = minMax(board, False)
                board[i] = " "
                # check for better move
                if (score > high_score):
                    high_score = score
                    move = i
    return move

# function to play game
def playGame():
    # start with empty game grid
    board = [" " for _ in range(9)]
    printBoard(board)
    # main game loop
    while True:
        # get user input
        user_input = input("Enter move (0-8), 'e' to exit: ")
        if (user_input.lower() == "e"):
            sys.exit()
        try:
            # convert into int
            choice = int(user_input)
            # space not available
            if (board[choice] != " "):
                continue
            # place player symbol
            board[choice] = "X"
        # non int value error
        except ValueError:
            continue
        # show board after player move
        printBoard(board)
        # check for player win
        if (checkWinner(board, "X")):
            print("You win!!")
            break
        if (isBoardFull(board)):
            print("Draw game.")
            break
        print("Super smart AI is planning it's move...")
        # best AI move
        player_ai = getBestMove(board)
        board[player_ai] = "O"
        # show board after AI move
        printBoard(board)
        # check for AI win
        if (checkWinner(board, "O")):
            print("Super smart AI wins!!")
            break
        if (isBoardFull(board)):
            print("You held AI to a draw.")
            break

if __name__ == "__main__":
    playGame()