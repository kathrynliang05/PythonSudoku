"""
Sudoku Game Template
--------------------
A complete implementation of a Sudoku game with:
- Puzzle generation
- Difficulty levels
- Save/load functionality
- Input validation
- Complete game loop

Structure:
1. SudokuGame Class - Core game logic
2. play_sudoku() - User interface and game loop
3. Helper Methods - Grid operations and validation
"""

import random
import copy
import ast
import os
from tokenize import generate_tokens


# =======================
# CORE GAME CLASS
# =======================
class SudokuGame:
    """
    Main game controller class
    Handles puzzle generation, solving, and game state management
    """

    # Difficulty configuration (empty cells percentage)
    DIFFICULTY_MAP = {
        'easy': 0.3,  # 30% cells removed
        'medium': 0.5,  # 50% cells removed
        'hard': 0.7  # 70% cells removed
    }

    def __init__(self, difficulty='medium', original_puzzle=None, solution=None, current_grid=None):
        """Initialize game state - new or loaded"""
        # [Implementation unchanged]
        self.difficulty = difficulty

        #If game already exists (if someone loads a game)
        if original_puzzle and current_grid:
            self.original_puzzle = original_puzzle
            self.current_grid = current_grid
        else:
            self.original_puzzle, self.current_grid = self.generate_sudoku()


    # =======================
    # PUZZLE GENERATION
    # =======================
    def generate_sudoku(self):
        """Generate new puzzle and its solution"""
        """
        Purpose: Creates a valid Sudoku puzzle with a unique solution based on the selected difficulty level.

        Process Flow:

            Grid Initialization: Creates a 9x9 grid filled with zeros

            Populates the three diagonal 3x3 boxes with random valid numbers using fill_box()

            Complete Solution Generation: Uses completed function (solve_sudoku()) to create a fully solved grid

            Puzzle Creation: Removes numbers strategically based on difficulty:

                Easy: ~30% cells removed (54-57 visible numbers)
                
                Medium: ~50% removed (36-40 visible numbers)
                
                Hard: ~70% removed (20-24 visible numbers)
        """

        #Structure of Sudoku board:
        #   2D list that is a 9x9

        grid = []
        size = 9

        #Populates the grid list as a 9x9 filled with 0s
        for row in range(size):
            grid.append([])
            for col in range(size):
                grid[row].extend([0])

        #Call fill_box to fill the three diagonal boxes
        # regions:  [0][0] to [2][2]
        #                   [3][3] to [5][5]
        #                           [6][6] to [8][8]
        for i in range(0, 7, 3):
            self.fill_box(grid, i, (i+2))

        #Fills in the rest of the grid to create the solution
        self.solve_sudoku(grid)
        self.solution = copy.deepcopy(grid)

        #Remove numbers based on difficulty
        if self.difficulty == 'easy':
            #Remove 30% of boxes, 54-57 visible numbers
            toRemove = random.randint(24, 27)

        elif self.difficulty == 'hard':
            #Remove 70%, 20-24
            toRemove = random.randint(57, 61)

        else: #medium
            # Remove 50%, 36-40
            toRemove = random.randint(41, 45)

        for i in range(toRemove):
            randRow = random.randint(0, size-1)
            randCol = random.randint(0, size-1)

            while(grid[randRow][randCol] == 0):
                #If the random spot generated already has been erased, generate a new coordinate point
                randRow = random.randint(0, size-1)
                randCol = random.randint(0, size-1)

            grid[randRow][randCol] = 0

        # return grid
        original = copy.deepcopy(grid)
        current = copy.deepcopy(grid)
        return original, current

    def fill_box(self, grid, min, max):
        """
        Fill 3x3 box with random numbers

        Parameters:
            Grid: the 9x9 that is filled with 0s or random numbers if other diagonals are filled in already
            Min: the starting point of the box (for example, if 0, then this box starts at [0][0])
            Max: the ending point of the box (for example, if 2, then this box ends at [2][2])
        """
        options = [1, 2, 3, 4, 5, 6, 7, 8, 9]

        for rows in range(min, max+1):
            for cols in range(min, max+1):
                grid[rows][cols] = options.pop(random.randint(0, len(options)-1))




    # =======================
    # SOLVING ALGORITHMS
    # =======================

    def solve_sudoku(self, grid):
        empty = self.find_empty_cell(grid)
        if not empty:
            return True
        row, col = empty

        for num in random.sample(range(1, 10), 9):
            if self.is_valid_move_in_grid(grid, row, col, num):
                grid[row][col] = num
                if self.solve_sudoku(grid):
                    return True
                grid[row][col] = 0
        return False



    # =======================
    # GAME STATE MANAGEMENT
    # =======================
    def find_empty_cell(self, grid=None):
        """Locate next empty cell coordinates"""
        # [Implementation unchanged]
        for row in range(9):
            for col in range(9):
                if grid[row][col] == 0:
                    return row, col
        return None

    def is_valid_move_in_grid(self, grid, row, col, num):
        """Locate next empty cell coordinates"""
        """
        Purpose: Validates whether placing a number (num) at a specific position (row, col) in a Sudoku grid adheres to Sudoku's core rules.

        Rules Verified:

            Row Uniqueness: num must not exist in the same row

            Column Uniqueness: num must not exist in the same column

            3x3 Box Uniqueness: num must not exist in the containing 3x3 subgrid
            
        return true if all three rules satisfied, otherwise return false
        """

        #check row uniqueness
        for c in range(9):
            if grid[row][c] == num:
                return False
        #check column uniqueness
        for r in range(9):
            if grid[r][col] == num:
                return False
        #3x3 box uniqueness
        """
        *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
        |  0  0  0  |  0  0  0  |  0  0  0  |       To get min of the 3x3:
        |  0  0  0  |  0  0  0  |  0  0  0  |       0, 1, 2 -> 0
        |  0  0  0  |  0  0  0  |  0  0  0  |       3, 4, 5 -> 3
        -------------------------------------       6, 7, 8 -> 6
        |  0  0  0  |  0  0  0  |  0  0  0  |
        |  0  0  0  |  0  0  0  |  0  0  0  |
        |  0  0  0  |  0  0  0  |  0  0  0  |
        -------------------------------------
        |  0  0  0  |  0  0  0  |  0  0  0  |
        |  0  0  0  |  0  0  0  |  0  0  0  |
        |  0  0  0  |  0  0  0  |  0  0  0  |
        *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
        """
        """
        [0][0]  [0][3]  [0][6]
        [3][0]  [3][3]  [3][6]
        [6][0]  [6][3]  [6][6]
        """
        rMin = (row//3)*3
        cMin = (col//3)*3

        for r in range(rMin, rMin+3):
            for c in range(cMin, cMin+3):
                if grid[r][c] == num:
                    return False

        return True


    def is_valid_move(self, row, col, num):
        """Validate move against current grid"""
        return self.is_valid_move_in_grid(self.current_grid, row, col, num)

    def is_complete(self):
        """Check if puzzle is fully populated"""
        # [Implementation unchanged]
        for r in self.current_grid:
            for c in r:
                if c == 0:
                    return False
        return True

    # =======================
    # VISUALIZATION & IO
    # =======================
    """
    *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
    |  0  0  0  |  0  0  0  |  0  0  0  |
    |  0  0  0  |  0  0  0  |  0  0  0  |
    |  0  0  0  |  0  0  0  |  0  0  0  |
    -------------------------------------
    |  0  0  0  |  0  0  0  |  0  0  0  |
    |  0  0  0  |  0  0  0  |  0  0  0  |
    |  0  0  0  |  0  0  0  |  0  0  0  |
    -------------------------------------
    |  0  0  0  |  0  0  0  |  0  0  0  |
    |  0  0  0  |  0  0  0  |  0  0  0  |
    |  0  0  0  |  0  0  0  |  0  0  0  |
    *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
    """
    def print_grid(self):
        """Display current grid with formatting"""
        print("*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*")
        for row in range(9):
            print("|", end="")
            for col in range(0, 9):
                if self.current_grid[row][col] == 0:
                    print(f"   ", end="")
                else:
                    print(f"  {self.current_grid[row][col]}", end="")
                if col == 2 or col == 5:
                    print("  |", end="")
            print("  |")
            if (row == 2 or row == 5):
                print("*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*")
        print("*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*")


    def save_progress(self, filename):
        """Save game state to file"""
        """
        may add try-except
        """
        try:
            # Checks if file exists
            if not os.path.exists(filename):
                raise FileNotFoundError("File Not Found")
            with open(filename, "r+") as file:
                #This checks if the file already has content in it, and alerts the user that this may overwrite its content
                if (os.path.getsize(filename) != 0):
                    print("This may override your file's content.")
                    choice = input("Is that okay? (Y/N) ").strip().lower()
                    if choice != 'y':
                        return None
                file.write(str(self.current_grid))
        except FileNotFoundError as excpt:
            print(f"Error: {excpt}")
            return None


    @classmethod
    def load_progress(cls, filename):
        """Load game state from file"""
        """
        may add try-except
        """
        try:
            #Checks if file exists
            if not os.path.exists(filename):
                raise FileNotFoundError("File Not Found")
            with open(filename, "r") as file:
                new_current = ast.literal_eval(file.read())

                #Checks if file content has a valid list size
                if len(new_current) != 9 or (len(new_current[0]) != 9):
                    raise ValueError()
                #Checks if file content has a valid list type
                if type(new_current[0][0]) != int:
                    raise ValueError()

                new_original = copy.deepcopy(new_current)
                loaded = SudokuGame(original_puzzle=new_original, current_grid=new_current)
                return loaded
        except FileNotFoundError as excpt:
            print(f"Error: {excpt}")
            return None
        except (SyntaxError, IndexError, ValueError):
            #Gets thrown if the file the player tries to load has content other than a 2D list
            print(f"Error: File contains invalid game syntax.")
            return None



# =======================
# GAME INTERFACE
# =======================
def play_sudoku():
    print("Welcome to Sudoku!")
    print("Choose an option:")
    print("1. New Game")
    print("2. Load Game")
    choice = input("Enter 1 or 2: ").strip()

    game = None
    if choice == '1':
        difficulty = input("Choose difficulty (easy, medium, hard): ").lower()
        if difficulty not in SudokuGame.DIFFICULTY_MAP:
            print("Invalid difficulty. Using medium.")
            difficulty = 'medium'
        game = SudokuGame(difficulty)
    elif choice == '2':
        filename = input("Enter filename to load: ").strip()
        game = SudokuGame.load_progress(filename)
        if not game:
            print("Starting new medium game instead.")
            game = SudokuGame('medium')
    else:
        print("Invalid choice. Starting new medium game.")
        game = SudokuGame('medium')

    while True:
        game.print_grid()

        if game.is_complete():

            print("\nCongrats, the puzzle is complete!!")
            break

        user_input = input("\nEnter move (row col num), 'save', 'load', 'reset', or 'quit': ").strip().lower()

        if user_input == 'quit':
            print("Thanks for playing!")
            break

        elif user_input == 'save':
            filename = input("Enter filename to save: ").strip()
            game.save_progress(filename)

        elif user_input == 'load':
            filename = input("Enter filename to load: ").strip()
            loaded_game = SudokuGame.load_progress(filename)
            if loaded_game:
                game = loaded_game
                print("Game loaded!")
            else:
                print("Loading failed. Continuing current game.")

        elif user_input == 'reset':
            #This is so if the player notices that they made a mistake, they can reset the board to try again
            game.current_grid = game.original_puzzle
            print("Game successfully reset.")

        else:
            try:
                parts = user_input.split()
                if len(parts) != 3:
                    raise ValueError("Enter 3 values separated by spaces")
                row = int(parts[0]) - 1
                col = int(parts[1]) - 1
                num = int(parts[2])

                if not (0 <= row <= 8 and 0 <= col <= 8 and 1 <= num <= 9):
                    raise ValueError("Values must be between 1-9")

                if game.original_puzzle[row][col] != 0:
                    print("Cannot modify original puzzle numbers!")
                    continue

                if not game.is_valid_move(row, col, num):
                    print("Invalid move! Conflict detected.")
                    continue

                game.current_grid[row][col] = num
                print("Move accepted!")

            except ValueError as e:
                print(f"Invalid input: {e}")


if __name__ == "__main__":
    play_sudoku()

