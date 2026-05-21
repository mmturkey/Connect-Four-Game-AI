import math
import time
from boardinit import *
from tree import *


class Solver:
    def __init__(self, depth=4, ai_piece=1, player_piece=2, algorithm="alpha beta Pruning", draw_tree=False):
        self.max_depth = depth
        self.ai_piece = ai_piece
        self.player_piece = player_piece
        self.algorithm = algorithm.lower()
        self.draw_tree = draw_tree
        self.tree = Tree(root_value=0, root_type="Max") if draw_tree else None
        self.node_counter = 0

    def solve(self, board):
        self.node_counter = 0
        if self.tree is None and self.draw_tree:
            self.tree = Tree(root_value=0, root_type="Max")

        root_node = self.tree.root if self.draw_tree else None

        if self.algorithm == "minmax":
            col, value = self.MiniMax(board, 0, True, root_node)
        elif self.algorithm == "alpha beta pruning":
            col, value = self.MiniMax_alpha_beta_pruning(board, 0, -math.inf, math.inf, True, root_node)
        elif self.algorithm == "expectminimax":
            col, value = self.ExpectedMinimax(board,0,True,root_node)
        else:
            raise ValueError("Unknown algorithm specified.")

        print("Num Nodes =", self.node_counter)
        return col, value

    def MiniMax_alpha_beta_pruning(self, board, depth, alpha, beta, is_maximizer=True, node=None):
        self.node_counter += 1
        if depth >= self.max_depth or board.available_places == 0:
            score = self.evaluate_board(board)[1]
            if self.draw_tree and node:
                node.value = score
            return None, score

        cols = self.get_neighbors(board)
        if is_maximizer:
            value = -math.inf
            best_col = None
            for col in cols:
                board.add_piece(col, self.ai_piece)
                child_node = self.tree.add_node(node, 0, "Min") if self.draw_tree else None
                _, score = self.MiniMax_alpha_beta_pruning(board, depth + 1, alpha, beta, False, child_node)
                board.remove_piece(col)

                if score > value:
                    value = score
                    best_col = col
                alpha = max(alpha, value)
                if alpha >= beta:
                    break
            if self.draw_tree and node:
                node.value = value
            return best_col, value
        else:
            value = math.inf
            best_col = None
            for col in cols:
                board.add_piece(col, self.player_piece)
                child_node = self.tree.add_node(node, 0, "Max") if self.draw_tree else None
                _, score = self.MiniMax_alpha_beta_pruning(board, depth + 1, alpha, beta, True, child_node)
                board.remove_piece(col)

                if score < value:
                    value = score
                    best_col = col
                beta = min(beta, value)
                if alpha >= beta:
                    break
            if self.draw_tree and node:
                node.value = value
            return best_col, value
    


    def ExpectedMinimax(self, board, depth, is_maximizer=True, node=None):
        self.node_counter += 1

        # Base case: If we reach the maximum depth or the board is full, return the evaluation score
        if depth >= self.max_depth or board.available_places == 0:
            score = self.evaluate_board(board)[1]
            if self.draw_tree and node:
                node.value = score
            return None, score

        
        if is_maximizer:
            max_score = float('-inf')
            best_col = None
            total_score = 0
            num_moves = 0

            
            for col in self.get_neighbors(board):
                
                board.add_piece(col, self.ai_piece)
                
                _, score = self.ExpectedMinimax(board, depth + 1, is_maximizer=False, node=None)
                board.remove_piece(col)

               
                total_score += score
                num_moves += 1
                if score > max_score:
                    max_score = score
                    best_col = col

           
            expected_score = total_score / num_moves if num_moves > 0 else 0
            return best_col, expected_score

        
        else:
            min_score = float('inf')
            best_col = None
            total_score = 0
            num_moves = 0

           
            for col in self.get_neighbors(board):
              
                board.add_piece(col, self.player_piece)
               
                _, score = self.ExpectedMinimax(board, depth + 1, is_maximizer=True, node=None)
                board.remove_piece(col)

               
                total_score += score
                num_moves += 1
                if score < min_score:
                    min_score = score
                    best_col = col

           
            expected_score = total_score / num_moves if num_moves > 0 else 0
            return best_col, expected_score


    def MiniMax(self, board, depth, is_maximizer=True, node=None):
        self.node_counter += 1
        if depth >= self.max_depth or board.available_places == 0:
            if self.draw_tree and node:
                node.value = self.evaluate_board(board)[1]
            return None, self.evaluate_board(board)[1]

        cols = self.get_neighbors(board)
        if is_maximizer:
            value = -math.inf
            best_col = None

            for col in cols:
                board.add_piece(col, self.ai_piece)
                child_node = self.tree.add_node(node, 0, "Min") if self.draw_tree else None
                _, score = self.MiniMax(board, depth + 1, False, child_node)
                board.remove_piece(col)  

                if score > value:
                    value = score
                    best_col = col
            if self.draw_tree and node:
                node.value = value
            return best_col, value
        else:
            value = math.inf
            best_col = None

            for col in cols:
                board.add_piece(col, self.player_piece)
                child_node = self.tree.add_node(node, 0, "Max") if self.draw_tree else None
                _, score = self.MiniMax(board, depth + 1, True, child_node)
                board.remove_piece(col)  

                if score < value:
                    value = score
                    best_col = col
            if self.draw_tree and node:
                node.value = value
            return best_col, value





    def evaluate_board(self, board):
        if board.available_places == 0:
            player_count = self.count_fours(board.current_state, self.player_piece)
            ai_count = self.count_fours(board.current_state, self.ai_piece)
            if player_count > ai_count:
                return None, -math.inf
            elif ai_count > player_count:
                return None, math.inf
            else:
                return None, 0
        return None, board.calculate_score(self.ai_piece)

    def get_neighbors(self, board):
        valid_columns = [col for col in range(board.columns) if board.first_empty_tile(col) is not None]
        return sorted(valid_columns, key=lambda col: self.evaluate_move(board, col), reverse=True)

    def evaluate_move(self, board, col):
    
        temp_board = theboard(parent=board) 
        temp_board.add_piece(col, self.ai_piece) 
        return self.evaluate_board(temp_board)[1]

    def count_fours(self, board_state, piece):
        count = 0
        for row in range(board_state.shape[0]):
            for col in range(board_state.shape[1] - 3):
                if all(board_state[row, col + i] == piece for i in range(4)):
                    count += 1

        for col in range(board_state.shape[1]):
            for row in range(board_state.shape[0] - 3):
                if all(board_state[row + i, col] == piece for i in range(4)):
                    count += 1

        for row in range(board_state.shape[0] - 3):
            for col in range(board_state.shape[1] - 3):
                if all(board_state[row + i, col + i] == piece for i in range(4)):
                    count += 1

        for row in range(3, board_state.shape[0]):
            for col in range(board_state.shape[1] - 3):
                if all(board_state[row - i, col + i] == piece for i in range(4)):
                    count += 1

        return count

# ////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
if __name__ == "__main__":
    print("Game loading...")
    board = theboard()
    turn = 0
    while board.available_places > 0:
        if turn % 2 == 0:
            solver = Solver(depth=8, draw_tree=False)
            start_time = time.time()
            col, value = solver.solve(board)
            end_time = time.time()
            print(f"Time taken = {end_time - start_time:.2f} seconds, Column = {col}")
            board.add_piece(col, 1)
        else:
            print(board)
            col = int(input("Enter Column: "))
            board.add_piece(col, 2)
        ai_fours = solver.count_fours(board.current_state, solver.ai_piece)
        player_fours = solver.count_fours(board.current_state, solver.player_piece)
        print(f"Current Number of Fours - AI: {ai_fours}, Player: {player_fours}")
        turn += 1
        if solver.draw_tree:
            solver.tree.draw_tree()
    print("Game over.")
