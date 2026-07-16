import tkinter as tk
from tkinter import messagebox

# Colors
BG_COLOR = "#1e1e2f"
GRID_COLOR = "#2c2c3e"
X_COLOR = "#ff6b6b"
O_COLOR = "#4ecdc4"
TEXT_COLOR = "#ffffff"

root = tk.Tk()
root.title("Tic Tac Toe")
root.configure(bg=BG_COLOR)
root.resizable(False, False)

current_player = "X"
board = [""] * 9
buttons = []

# Top status (turn)
status_label = tk.Label(
    root,
    text="Player X's Turn",
    font=("Arial", 14, "bold"),
    bg=BG_COLOR,
    fg="#ffd166"
)
status_label.grid(row=1, column=0, columnspan=3, pady=5)

# ---- result label
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 13, "bold"),
    bg=BG_COLOR,
    fg="#00ffcc"
)
result_label.grid(row=5, column=0, columnspan=3, pady=5)

def check_winner():
    win_positions = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for pos in win_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]] != "":
            return board[pos[0]]
    return None

def is_draw():
    return "" not in board

def on_click(index):
    global current_player
    
    if board[index] == "":
        board[index] = current_player
        buttons[index].config(
            text=current_player,
            fg=X_COLOR if current_player == "X" else O_COLOR
        )
        
        winner = check_winner()
        
        if winner:
            result_label.config(text=f"🏆 Player {winner} Wins!")
            status_label.config(text="Game Over")
            disable_buttons()
            return
        
        if is_draw():
            result_label.config(text="🤝 It's a Draw!")
            status_label.config(text="Game Over")
            disable_buttons()
            return
        
        current_player = "O" if current_player == "X" else "X"
        status_label.config(text=f"Player {current_player}'s Turn")

def disable_buttons():
    for btn in buttons:
        btn.config(state="disabled")

def reset_game():
    global board, current_player
    board = [""] * 9
    current_player = "X"
    
    for btn in buttons:
        btn.config(text="", state="normal")
    
    status_label.config(text="Player X's Turn")
    result_label.config(text="")  # clear result

# Title
title = tk.Label(root, text="Tic Tac Toe", font=("Arial", 20, "bold"),
                 bg=BG_COLOR, fg=TEXT_COLOR)
title.grid(row=0, column=0, columnspan=3, pady=10)

# Buttons grid
for i in range(9):
    btn = tk.Button(root, text="", font=("Arial", 24, "bold"),
                    width=5, height=2,
                    bg=GRID_COLOR, fg=TEXT_COLOR,
                    activebackground="#3c3c5e",
                    command=lambda i=i: on_click(i))
    
    btn.grid(row=(i//3)+2, column=i%3, padx=5, pady=5)
    buttons.append(btn)

# Restart button
reset_btn = tk.Button(root, text="Restart Game", font=("Arial", 12),
                      bg="#ffd166", fg="black",
                      command=reset_game)
reset_btn.grid(row=6, column=0, columnspan=3, pady=10)

root.mainloop()