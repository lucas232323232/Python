#Goal: Try to make Tic Tac Toe completely by myself, no help!

def printBoard(b):
    for row in range(len(b)):
        for col in range(len(b[0])):
            print(b[row][col] + " ", end = "")
        print()

def checkWin(turn, board):
    #horizontal
    if (board[0][0] == turn and board[0][1] == turn and board[0][2] == turn):
        return True
    elif (board[1][0] == turn and board[1][1] == turn and board[1][2] == turn):
        return True
    elif (board[2][0] == turn and board[2][1] == turn and board[2][2] == turn):
        return True
    
    #vertical
    elif (board[0][0] == turn and board[1][0] == turn and board[2][0] == turn):
        return True
    elif (board[0][1] == turn and board[1][1] == turn and board[2][1] == turn):
        return True
    elif (board[0][2] == turn and board[1][2] == turn and board[2][2] == turn):
        return True
    
    #diagonal ///
    elif (board[2][0] == turn and board[1][1] == turn and board[0][2] == turn):
        return True
    #\
    elif (board[0][0] == turn and board[1][1] == turn and board[2][2] == turn):
        return True
    else:
        return False

board = [
    ["_", "_", "_"],
    ["_", "_", "_"],
    ["_", "_", "_"]
]

turn = "X"
turns = 0

while (True):
    printBoard(board)
    print("Player " + turn + ", it is your turn.")
    row = int(input("Please enter the row : "))
    col = int(input("Please enter the column : "))

    row-=1
    col-=1

    if (row < 0 or row > 2 or col < 0 or col > 2 or board[row][col] != "_"):
        print("You cannot go there.")
    else:
        board[row][col] = turn

        win = checkWin(turn, board)
        if (win == True):
            printBoard(board)
            print("Player " + turn + " wins!")
            break
        else:
            if (turn == "X"):
                turn = "O"
            else:
                turn = "X"
            turns+=1
    
    if (turns == 9):
        printBoard(board)
        print("It is a tie!")
        break