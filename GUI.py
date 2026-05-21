import tkinter as tk
from tkinter import messagebox
from boardinit import theboard
from game_solver import Solver
import random
import time
import tree


class Connect4GUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Connect 4")
        self.root.configure(bg="black")
        self.board = theboard()  
        self.turn = 0  # 0 for player, 1 for AI
        self.ai_piece = 1
        self.player_piece = 2
        self.algorithm = "alpha beta pruning" 
        self.predrawing()
        

    def predrawing(self):
        self.canvas = tk.Canvas(self.root, width=700, height=600, bg="blue")
        self.canvas.grid(row=0, column=0, columnspan=7)
        self.canvas.bind("<Button-1>", self.handle_mouse_click)
        self.draw_board()

        # Creating menu
        self.algorithm_menu = tk.OptionMenu(self.root,
        tk.StringVar(value=self.algorithm),"minmax","alpha beta pruning","expectminimax",command=self.change_algorithm)
        self.algorithm_menu.grid(row=1, column=0, columnspan=7)

    def draw_board(self):
        self.canvas.delete("all")  # Clear the canvas
        for row in range(self.board.rows):
            for col in range(self.board.columns):
                x1 = col * 100 + 10 #*100 34an 7gmo & +10  34an a8yr elmakan bta3o 
                y1 = row * 100 + 10
                x2 = x1 + 80
                y2 = y1 + 80
                color = "black"
                if self.board.current_state[row, col] == 1:
                    color = "red"  # AI's move
                elif self.board.current_state[row, col] == 2:
                    color = "yellow"  # Player's move
                self.canvas.create_oval(x1, y1, x2, y2, fill=color, outline="black")

    def handle_mouse_click(self, event):
        clicked_col=event.x // 100  # Each column is 100 pixels wide
        if 0 <= clicked_col < self.board.columns:  
            self.player_move(clicked_col)


    def probabilistic_column_selection(self, col):
        if col == 0:  
            probability_distribution = [0.6, 0.4]
            columns = [col, col + 1]
        elif col == self.board.columns - 1:  
            probability_distribution = [0.4, 0.6]
            columns = [col - 1, col]
        else:
            probability_distribution = [0.2, 0.6, 0.2]
            columns = [col - 1, col, col + 1]

        selected_col = random.choices(columns, probability_distribution)[0]
        return selected_col

    

    def player_move(self, col):
        if (self.algorithm=="expectminimax"):
            print("The selected col is",col+1)
            col = self.probabilistic_column_selection(col)
            print("The column filled is",col+1)
        if self.board.first_empty_tile(col) is not None:
            self.board.add_piece(col, self.player_piece)
            self.draw_board()
            if self.board.is_terminal():
                ai_fours = Solver.count_fours(self.board.current_state, self.ai_piece)
                player_fours = Solver.count_fours(self.board.current_state, self.player_piece)
                Scores_message = "Scores:\n" + "AI scored: " + str(ai_fours) + "\n" + "Player scored: " + str(player_fours) + "."
                self.end_game(Scores_message,0)
                if (ai_fours==player_fours):
                    self.end_game("Draw",1)
                else:
                    self.end_game("Player wins!",1)
            else:
                self.ai_move()

    def ai_move(self):
        start_time = time.time()
        solver = Solver(algorithm=self.algorithm,draw_tree=True)
        col,val = solver.solve(self.board)  
        self.board.add_piece(col, self.ai_piece)
        self.draw_board()
        end_time = time.time()
        print(f"Time taken = {end_time - start_time:.2f} seconds, Column = {col+1}")
        ai_fours = solver.count_fours(self.board.current_state, self.ai_piece)
        player_fours = solver.count_fours(self.board.current_state, self.player_piece)
        print("AI score:",ai_fours)
        print("Player score:",player_fours)
        print(self.board)
        # if solver.draw_tree:
        #     filename = f"tree_{self.turn}.svg"
        #     solver.tree.draw_tree(filename)
        #     print("Tree saved as", filename)
        if self.board.is_terminal():
            # ai_fours = solver.count_fours(self.board.current_state, self.ai_piece)
            # player_fours = solver.count_fours(self.board.current_state, self.player_piece)
            Scores_message = "Scores:\n" + "AI scored: " + str(ai_fours) + "\n" + "Player scored: " + str(player_fours) + "."
            self.end_game(Scores_message,0)
            if (ai_fours==player_fours):
                self.end_game("Draw",1)
            else:
                self.end_game("AI wins!",1)
            

    def change_algorithm(self, selected_algorithm):
        self.algorithm = selected_algorithm

    def end_game(self, message,flag):
        messagebox.showinfo("Game Over", message)
        if flag==1:
            self.root.quit()


if __name__ == "__main__":
    root = tk.Tk()
    app = Connect4GUI(root)
    root.mainloop()
