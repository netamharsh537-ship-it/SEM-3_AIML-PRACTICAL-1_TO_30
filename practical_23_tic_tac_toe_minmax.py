# Practical 23: Tic-Tac-Toe using Min-Max (you are O, computer is X)
WINS = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def winner(b):
    for i, j, k in WINS:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None

def minimax(b, player):
    w = winner(b)
    if w:
        return (1 if w == "X" else -1), None
    if " " not in b:
        return 0, None
    results = []
    for i in range(9):
        if b[i] == " ":
            b[i] = player
            score, _ = minimax(b, "O" if player == "X" else "X")
            b[i] = " "
            results.append((score, i))
    return max(results) if player == "X" else min(results)

def show(b):
    for r in range(0, 9, 3):
        print("|".join(b[r:r+3]))
    print()

board = [" "] * 9
turn = "O"
while not winner(board) and " " in board:
    if turn == "O":
        move = input("Your move (1-9): ")
        if move not in list("123456789") or board[int(move)-1] != " ":
            print("Invalid move")
            continue
        board[int(move)-1] = "O"
    else:
        board[minimax(board, "X")[1]] = "X"
    show(board)
    turn = "X" if turn == "O" else "O"

print("Winner:", winner(board) or "Draw")
