from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)

# Check winner
def check_winner(board):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for cond in win_conditions:
        if board[cond[0]] == board[cond[1]] == board[cond[2]] != "":
            return board[cond[0]]
    return "Draw" if "" not in board else None

# Minimax Algorithm
def minimax(board, depth, is_maximizing):
    result = check_winner(board)
    if result == "O": return 10 - depth
    if result == "X": return depth - 10
    if result == "Draw": return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == "":
                board[i] = "O"
                score = minimax(board, depth+1, False)
                board[i] = ""
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == "":
                board[i] = "X"
                score = minimax(board, depth+1, True)
                board[i] = ""
                best_score = min(score, best_score)
        return best_score

# AI Move
def best_move(board):
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == "":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = ""
            if score > best_score:
                best_score = score
                move = i
    return move

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/move", methods=["POST"])
def move():
    data = request.json
    board = data["board"]
    move = best_move(board)
    return jsonify({"move": move})

if __name__ == "__main__":
    app.run(debug=True)
