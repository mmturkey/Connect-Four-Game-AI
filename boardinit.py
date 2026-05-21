import numpy as np
import time


class theboard:
    def __init__(self,parent=None,rows=6,columns=7):
        

        if parent:
            self.current_state = parent.current_state.copy()
            self.f = 0
            self.rows = parent.rows
            self.columns = parent.columns
            self.available_places = parent.available_places
        else:
            self.current_state = np.zeros((rows, columns))
            self.f = 0
            self.rows = rows
            self.columns = columns
            self.available_places = int(rows * columns)
    def board_loading(self, state):
        if state is not None:
            self.current_state = np.array(state)

            print("current state"+self.current_state)
            self.rows,self.columns = self.current_state.shape
            self.available_places = (self.current_state==0).sum()
    def __hash__(self):
        return hash(self.current_state.tostring())
    def __eq__(self, other):
        return self.f == other.f

    def __lt__(self, other):
        return self.f < other.f
    def __str__(self):
        displayed_string = ""
       
        for row in range(self.rows):
            displayed_string += "| "
           
            for col in range(self.columns):
                displayed_string += str(self.current_state[row][col]) + " | "
            displayed_string += "\n"
       
        displayed_string += "--" * (self.columns * 3 + 1) + "\n"
       
        displayed_string += "   "
        for i in range(1, self.columns + 1):
            displayed_string += str(i) + "     "
        displayed_string += "\n"
        return displayed_string
    
    def getrow(self):
        return self.rows

    def evaluate_window(self, window, piece):
        score = 0
        opposite_piece = 1 if piece == 2 else 2  

        if window.count(piece) == 4:
            score += 1000
        elif window.count(piece) == 3 and window.count(0) == 1:
            score += 5
        elif window.count(piece) == 2 and window.count(0) == 2:
            score += 2

        if window.count(opposite_piece) == 3 and window.count(0) == 1:
            score -= 5
        if window.count(opposite_piece) == 4:
            score -= 1000

        return score



    def calculate_score(self, piece):
        score = 0
        center_array = [int(i) for i in list(self.current_state[:, self.columns // 2])]
        center_count = center_array.count(piece)
        score += center_count * 3
        for r in range(self.rows):
            row_array = [int(i) for i in list(self.current_state[r, :])]
            for c in range(self.columns - 3):
                window = row_array[c:c + 4]
                score += self.evaluate_window(window, piece)

        
        for c in range(self.columns):
            col_array = [int(i) for i in list(self.current_state[:, c])]
            for r in range(self.rows - 3):
                window = col_array[r:r + 4]
                score += self.evaluate_window(window, piece)

        
        for r in range(self.rows - 3):
            for c in range(self.columns - 3):
                window = [self.current_state[r + i][c + i] for i in range(4)]
                score += self.evaluate_window(window, piece)

        
        for r in range(self.rows - 3):
            for c in range(self.columns - 3):
                window = [self.current_state[r + 3 - i][c + i] for i in range(4)]
                score += self.evaluate_window(window, piece)

        self.f = score
        return self.f

    def first_empty_tile(self, col):
        if not isinstance(col, int):  # Ensure col is an integer
            raise ValueError(f"Column index must be an integer. Received: {col}")
        for i in range(self.current_state.shape[0] - 1, -1, -1):  # Iterate from bottom to top
            if self.current_state[i, col] == 0:  # Access scalar value
                return i
        return None  # No empty tile found


    def add_piece(self, col, value):
        row = self.first_empty_tile(col)
        if row is not None:
            self.current_state[row][col] = value
            self.available_places -= 1
            return True
        return False
    def remove_piece(self, col):
        for row in range(self.current_state.shape[0]):
            if self.current_state[row][col] != 0:
                self.current_state[row][col] = 0
                self.available_places += 1
                break
    def is_terminal(self):
        return self.available_places == 0
if __name__=="__main__":

    # Example usage:
    board =theboard()
    print(board.available_places)
    board.add_piece(3, 1)
    board.add_piece(3, 2)
    board.add_piece(2, 1)
    board.add_piece(2, 2)
    board.add_piece(1, 1)
    board.add_piece(1, 2)
    board.add_piece(0, 1)
    board.add_piece(3, 1)
    board.add_piece(3, 2)
    board.add_piece(5, 1)
    board.add_piece(5, 2)
    board.add_piece(0, 1)
    board.add_piece(0, 2)
    board.add_piece(0, 1)
    board.add_piece(0, 2)
    board.add_piece(0, 1)
    board.add_piece(3, 2)

    print(board.available_places)
    print("Board state:")
    starttime= time.time()
    print(board.current_state)
    endtime = time.time()
    print(endtime-starttime)
