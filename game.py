import tkinter as tk
import random

WIDTH = 600
HEIGHT = 400
SIZE = 20
SPEED = 100

class SnakeGame:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Snake Game")

        self.canvas = tk.Canvas(self.root, width=WIDTH, height=HEIGHT, bg="black")
        self.canvas.pack()

        self.restart_button = tk.Button(self.root, text="Restart", command=self.restart_game)
        self.restart_button.pack()

        self.reset_game()

        # Controls
        self.root.bind("<Up>", lambda e: self.change_dir("Up"))
        self.root.bind("<Down>", lambda e: self.change_dir("Down"))
        self.root.bind("<Left>", lambda e: self.change_dir("Left"))
        self.root.bind("<Right>", lambda e: self.change_dir("Right"))

        self.run()
        self.root.mainloop()

    def reset_game(self):
        self.snake = [(100, 100), (80, 100), (60, 100)]
        self.direction = "Right"
        self.score = 0
        self.running = True
        self.food = self.create_food()

    def restart_game(self):
        self.canvas.delete("all")
        self.reset_game()
        self.run()

    def create_food(self):
        x = random.randint(0, (WIDTH - SIZE) // SIZE) * SIZE
        y = random.randint(0, (HEIGHT - SIZE) // SIZE) * SIZE
        return (x, y)

    def change_dir(self, new_dir):
        opposites = {"Up":"Down", "Down":"Up", "Left":"Right", "Right":"Left"}
        if new_dir != opposites.get(self.direction):
            self.direction = new_dir

    def run(self):
        if not self.running:
            return

        x, y = self.snake[0]

        if self.direction == "Up":
            y -= SIZE
        elif self.direction == "Down":
            y += SIZE
        elif self.direction == "Left":
            x -= SIZE
        elif self.direction == "Right":
            x += SIZE

        new_head = (x, y)

        # Collision
        if (x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT or new_head in self.snake):
            self.running = False
            self.canvas.create_text(WIDTH/2, HEIGHT/2,
                                    text="GAME OVER",
                                    fill="red",
                                    font=("Arial", 30, "bold"))

            self.canvas.create_text(WIDTH/2, HEIGHT/2 + 50,
                                    text=f"Score: {self.score}",
                                    fill="white",
                                    font=("Arial", 22, "bold"))
            return

        self.snake.insert(0, new_head)

        # Food
        if new_head == self.food:
            self.score += 1
            self.food = self.create_food()
        else:
            self.snake.pop()

        self.canvas.delete("all")

        #  snake with eyes 
        for i, part in enumerate(self.snake):
            x, y = part

            if i == 0:
                # Head
                self.canvas.create_rectangle(x, y, x+SIZE, y+SIZE, fill="green")

                # Eyes based on direction
                if self.direction == "Right":
                    self.canvas.create_oval(x+12, y+5, x+16, y+9, fill="white")
                    self.canvas.create_oval(x+12, y+11, x+16, y+15, fill="white")

                elif self.direction == "Left":
                    self.canvas.create_oval(x+4, y+5, x+8, y+9, fill="white")
                    self.canvas.create_oval(x+4, y+11, x+8, y+15, fill="white")

                elif self.direction == "Up":
                    self.canvas.create_oval(x+5, y+4, x+9, y+8, fill="white")
                    self.canvas.create_oval(x+11, y+4, x+15, y+8, fill="white")

                elif self.direction == "Down":
                    self.canvas.create_oval(x+5, y+12, x+9, y+16, fill="white")
                    self.canvas.create_oval(x+11, y+12, x+15, y+16, fill="white")

            else:
                # Body
                self.canvas.create_rectangle(x, y, x+SIZE, y+SIZE, fill="green")

        # Draw food
        self.canvas.create_oval(self.food[0], self.food[1],
                                self.food[0]+SIZE, self.food[1]+SIZE,
                                fill="red")

        # Centered Score
        self.canvas.create_text(WIDTH/2, 20,
                                text=f"SCORE: {self.score}",
                                fill="white",
                                font=("Arial", 18, "bold"))

        self.root.after(SPEED, self.run)

SnakeGame()