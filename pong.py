import tkinter as tk
import random

# Window setup
root = tk.Tk()
root.title("Advanced Pong Game")
root.resizable(False, False)

WIDTH = 800
HEIGHT = 600

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#0f172a")
canvas.pack()

# Paddle size
PADDLE_W = 10
PADDLE_H = 100

# Left paddle
left_paddle = canvas.create_rectangle(
    30, HEIGHT//2 - 50, 40, HEIGHT//2 + 50, fill="#22c55e"
)

# Right paddle
right_paddle = canvas.create_rectangle(
    WIDTH - 40, HEIGHT//2 - 50, WIDTH - 30, HEIGHT//2 + 50, fill="#3b82f6"
)

# Ball
ball = canvas.create_oval(
    WIDTH//2 - 10, HEIGHT//2 - 10,
    WIDTH//2 + 10, HEIGHT//2 + 10,
    fill="#facc15"
)

ball_dx = 3
ball_dy = 3

# Score
left_score = 0
right_score = 0

score_text = canvas.create_text(
    WIDTH//2, 30,
    text="0 : 0",
    fill="white",
    font=("Courier", 24, "bold")
)

# -------- MOVEMENT WITH BOUNDARY --------
def move_paddle(paddle, dx, dy):
    x1, y1, x2, y2 = canvas.coords(paddle)

    if y1 + dy < 0 or y2 + dy > HEIGHT:
        dy = 0
    if x1 + dx < 0 or x2 + dx > WIDTH:
        dx = 0

    canvas.move(paddle, dx, dy)

# Left paddle (WASD)
def left_up(e): move_paddle(left_paddle, 0, -20)
def left_down(e): move_paddle(left_paddle, 0, 20)
def left_left(e): move_paddle(left_paddle, -20, 0)
def left_right(e): move_paddle(left_paddle, 20, 0)

# Right paddle (Arrows)
def right_up(e): move_paddle(right_paddle, 0, -20)
def right_down(e): move_paddle(right_paddle, 0, 20)
def right_left(e): move_paddle(right_paddle, -20, 0)
def right_right(e): move_paddle(right_paddle, 20, 0)

# Bind keys
root.bind("w", left_up)
root.bind("s", left_down)
root.bind("a", left_left)
root.bind("d", left_right)

root.bind("<Up>", right_up)
root.bind("<Down>", right_down)
root.bind("<Left>", right_left)
root.bind("<Right>", right_right)

# -------- RESTART --------
def restart_game():
    global left_score, right_score, ball_dx, ball_dy

    left_score = 0
    right_score = 0

    canvas.itemconfig(score_text, text="0 : 0")

    canvas.coords(ball, WIDTH//2-10, HEIGHT//2-10, WIDTH//2+10, HEIGHT//2+10)

    ball_dx = random.choice([-3, 3])
    ball_dy = random.choice([-3, 3])

# Button
tk.Button(root, text="Restart", command=restart_game).pack(pady=10)

# -------- BALL RESET --------
def reset_ball():
    global ball_dx, ball_dy
    canvas.coords(ball, WIDTH//2-10, HEIGHT//2-10, WIDTH//2+10, HEIGHT//2+10)
    ball_dx = random.choice([-3, 3])
    ball_dy = random.choice([-3, 3])

# -------- GAME LOOP --------
def game_loop():
    global ball_dx, ball_dy, left_score, right_score

    canvas.move(ball, ball_dx, ball_dy)
    pos = canvas.coords(ball)

    # Top/bottom
    if pos[1] <= 0 or pos[3] >= HEIGHT:
        ball_dy *= -1

    # Paddle collision
    lp = canvas.coords(left_paddle)
    rp = canvas.coords(right_paddle)

    if pos[0] <= lp[2] and lp[1] < pos[3] and lp[3] > pos[1]:
        ball_dx *= -1

    if pos[2] >= rp[0] and rp[1] < pos[3] and rp[3] > pos[1]:
        ball_dx *= -1

    # Scoring
    if pos[0] <= 0:
        right_score += 1
        reset_ball()

    if pos[2] >= WIDTH:
        left_score += 1
        reset_ball()

    canvas.itemconfig(score_text, text=f"{left_score} : {right_score}")

    root.after(20, game_loop)

# Start
game_loop()
root.mainloop()