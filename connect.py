import tkinter as tk

ROWS = 6
COLS = 7
CELL_SIZE = 80

class ConnectFour:
    def __init__(self, root):
        self.root = root
        self.root.title("Connect Four")

        # Colors
        self.bg_color = "#1e1e2f"
        self.board_color = "#2a2a40"
        self.empty_color = "#dcdde1"
        self.p1_color = "#00cec9"
        self.p2_color = "#a29bfe"

        self.canvas = tk.Canvas(root,
                                width=COLS*CELL_SIZE,
                                height=ROWS*CELL_SIZE,
                                bg=self.board_color,
                                highlightthickness=0)
        self.canvas.pack()

        self.board = [["" for _ in range(COLS)] for _ in range(ROWS)]
        self.current_player = "P1"

        self.label = tk.Label(root, text="Player 1 Turn",
                              font=("Arial", 16, "bold"),
                              bg=self.bg_color, fg="white")
        self.label.pack(fill="x")

        #  Restart Button
        self.restart_btn = tk.Button(root,
                                    text="Restart Game",
                                    font=("Arial", 12, "bold"),
                                    bg="#6c5ce7",
                                    fg="white",
                                    command=self.restart_game)
        self.restart_btn.pack(pady=8)

        root.configure(bg=self.bg_color)

        self.canvas.bind("<Button-1>", self.drop_piece)

        self.draw_board()

    def draw_board(self):
        self.canvas.delete("all")

        for r in range(ROWS):
            for c in range(COLS):
                x1 = c * CELL_SIZE
                y1 = r * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                self.canvas.create_rectangle(x1, y1, x2, y2,
                                             fill=self.board_color,
                                             outline="")

                padding = 8
                color = self.empty_color

                if self.board[r][c] == "P1":
                    color = self.p1_color
                elif self.board[r][c] == "P2":
                    color = self.p2_color

                self.canvas.create_oval(
                    x1 + padding, y1 + padding,
                    x2 - padding, y2 - padding,
                    fill=color, outline=""
                )

    def drop_piece(self, event):
        col = event.x // CELL_SIZE

        if col < 0 or col >= COLS:
            return

        for row in range(ROWS - 1, -1, -1):
            if self.board[row][col] == "":
                self.board[row][col] = self.current_player
                break
        else:
            return

        if self.check_winner(row, col):
            self.label.config(text=f"{self.current_player} Wins!")
            self.canvas.unbind("<Button-1>")
        else:
            self.current_player = "P2" if self.current_player == "P1" else "P1"
            self.label.config(text=f"{self.current_player} Turn")

        self.draw_board()

    def check_winner(self, row, col):
        player = self.board[row][col]

        def count(dx, dy):
            r, c = row + dx, col + dy
            cnt = 0
            while 0 <= r < ROWS and 0 <= c < COLS and self.board[r][c] == player:
                cnt += 1
                r += dx
                c += dy
            return cnt

        for dx, dy in [(1,0), (0,1), (1,1), (1,-1)]:
            if 1 + count(dx, dy) + count(-dx, -dy) >= 4:
                return True
        return False

    def restart_game(self):
        #  Reset board
        self.board = [["" for _ in range(COLS)] for _ in range(ROWS)]
        self.current_player = "P1"
        self.label.config(text="Player 1 Turn")

        # Re-enable clicking
        self.canvas.bind("<Button-1>", self.drop_piece)

        self.draw_board()


if __name__ == "__main__":
    root = tk.Tk()
    game = ConnectFour(root)
    root.mainloop()