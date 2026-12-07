"""
Day 3: the input is a grid of characters where '#' marks a tree. Count the squares whose four
corners are all trees. Part 2 also counts squares that are tilted (rotated).

Approach:
    - A Square object stores the (row, col) of its four corners.
    - SquareCounter tries every cell as a top-left corner, every size that fits, and
      checks whether all four corners are '#'.
    - For rotated squares, the corners are slid one cell along their edge at a time
      (see Square.rotate_square) and re-checked.
"""
from typing import Tuple


def parse_input(input_in: str)-> list[list[str]]:
    """Turn the text into a grid: a list of rows, where each row is a list of characters."""
    # split on new lines to get the rows, then list("#.#") -> ['#', '.', '#'] per row
    return [list(each) for each in input_in.split('\n')]

class Square:
    """Holds the (row, col) position of a square's four corners."""
    tl_corner_position: Tuple[int, int]
    tr_corner_position: Tuple[int, int]
    br_corner_position: Tuple[int, int]
    bl_corner_position: Tuple[int, int]

    def rotate_square(self):
        """Slide every corner one cell along its edge, in a clockwise direction.

        Row 0 is the top of the grid, so +1 on a row means moving DOWN and +1 on a column means
        moving RIGHT. Each corner moves toward the next corner clockwise, which tilts the square.
        After `size` rotations the corners have swapped places and it is the same
        axis-aligned square again.
        """
        # top-left moves right along the top edge
        self.tl_corner_position = (self.tl_corner_position[0], self.tl_corner_position[1]+1)
        # top-right moves down the right edge
        self.tr_corner_position = (self.tr_corner_position[0]+1, self.tr_corner_position[1])
        # bottom-right moves left along the bottom edge
        self.br_corner_position = (self.br_corner_position[0], self.br_corner_position[1]-1)
        # bottom-left moves up the left edge
        self.bl_corner_position = (self.bl_corner_position[0]-1, self.bl_corner_position[1])

    def set_square(self, size: int, current_position: Tuple[int, int]):
        """Place an axis-aligned (not tilted) square with its top-left corner at current_position.

        `size` is the distance between corners, so a size 1 square covers a 2x2 block of cells.
        """
        # top-left is where we start
        self.tl_corner_position: Tuple[int, int] = current_position
        # top-right: same row, `size` columns to the right
        self.tr_corner_position: Tuple[int, int] = (current_position[0], current_position[1]+size)
        # bottom-right: `size` rows down and `size` columns right
        self.br_corner_position: Tuple[int, int] = (current_position[0]+size, current_position[1]+size)
        # bottom-left: `size` rows down, same column
        self.bl_corner_position: Tuple[int, int] = (current_position[0]+size, current_position[1])

class SquareCounter:
    """Searches a grid and counts squares whose four corners are all trees."""
    input_mesh: list[list[str]]
    current_position: Tuple[int,int]
    tree_char: str

    def __init__(self, mesh_in: str):
        # the grid of characters
        self.input_mesh = parse_input(mesh_in)
        # the (row, col) we are currently using as a top-left corner
        self.current_position = (0,0)
        # the character that counts as a tree
        self.tree_char = '#'
        # one reusable Square object whose corners we move around
        self.square: Square = Square()

    def square_fits(self, size) -> bool:
        """Return True if a square of this size starting at current_position stays inside the grid."""
        # First let's check if our current size fits
        row_size, column_size = len(self.input_mesh), len(self.input_mesh[0])
        # the far corner is at (row+size, col+size). Indexes run 0..len-1, so that must be
        # strictly less than the grid's length, which is why this uses >= to say "doesn't fit".
        if self.current_position[0]+size >= row_size or self.current_position[1]+size >= column_size:
            return False
        return True

    def square_exists(self) -> bool:
        """Return True if all four corners of the current Square are trees."""
        # look up the character in the grid at each corner: input_mesh[row][col]
        tl_corner: str = self.input_mesh[self.square.tl_corner_position[0]][self.square.tl_corner_position[1]]
        tr_corner: str = self.input_mesh[self.square.tr_corner_position[0]][self.square.tr_corner_position[1]]
        br_corner: str = self.input_mesh[self.square.br_corner_position[0]][self.square.br_corner_position[1]]
        bl_corner: str = self.input_mesh[self.square.bl_corner_position[0]][self.square.bl_corner_position[1]]

        # chained == means all five values are equal, so every corner must be a tree
        return tl_corner == tr_corner == bl_corner == br_corner == self.tree_char

    def count_squares(self, include_rotated_squares:bool = False) -> int:
        """Count every square in the grid (optionally including tilted ones)."""
        counter = 0
        # try every cell as the top-left corner of a square
        for row in range(len(self.input_mesh)):
            for col in range(len(self.input_mesh[0])):
                # update our position
                self.current_position = (row, col)
                # start with the smallest square and grow it until it no longer fits in the grid
                size = 1
                while self.square_fits(size):
                    counter += self.count_possible_combinations(size=size, count_rotated_squares=include_rotated_squares)
                    size += 1

        return counter

    def count_possible_combinations(self, size, count_rotated_squares: bool) -> int:
        """Count the squares of one size at current_position (the plain one, or its tilted versions)."""
        squares_counted: int = 0
        # our start position
        # (put the corners at their un-tilted spots for this position and size)
        self.square.set_square(size=size, current_position=self.current_position)

        # if our size is < 2 we cannot rotate
        # (a size 1 square tilted by one step lands on the same cells, so there are no new squares)
        if size < 2:
            squares_counted += 1 if self.square_exists() else 0
        else:
            # count the rotations
            if count_rotated_squares:
                # rotate `size` times, checking after each rotation.
                # The un-tilted square is not checked before the loop, but the final rotation
                # puts the corners back on the original four cells (just shuffled between
                # corners), so the un-tilted square is still counted exactly once, by the last pass.
                for _ in range(size):
                    self.square.rotate_square()
                    squares_counted += 1 if self.square_exists() else 0
            # Just count the square without rotation
            else:
                squares_counted += 1 if self.square_exists() else 0

        return squares_counted

if __name__ == '__main__':
    # the grid files to test (each is a text file of '#' and other characters)
    shape_files: list[str] = [
        'shape1',
        'shape2',
        'shape3',
        'shape4',
        'shape5',
        'shape6',
        'shape7',
        'shape8',
        'shape9',
        'shape10',
        'my_input',
        'shape11',
        'shape12',
        'shape13',
        'shape14',
        'shape15',
        'shape16',
        'shape17',
        'my_input_2'
    ]
    # the expected count for each file above, in the same order
    answers: list[int] = [
        1,1,1,1,2,2,2,2,5,30,357,1,1,1,6,6,5,196,1588
    ]
    # whether to count tilted squares for each file above (False = Part 1 rules, True = Part 2 rules)
    include_rotation: list[bool] = [
        False, False, False, False, False, False, False, False, False, False, False,
        True, True, True, True, True, True, True, True
    ]

    # zip walks the three lists together, so each file gets its own expected answer and setting
    for filename,answer,rotate in zip(shape_files, answers, include_rotation):
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        my_counter = SquareCounter(mesh_in=content)
        count_answer = my_counter.count_squares(include_rotated_squares=rotate)
        # report what we got next to what was expected, with PASS/FAIL
        print(
            f"{filename} -> rotation {rotate} " \
            f"count {count_answer} expected {answer} result {'PASS' if count_answer == answer else 'FAIL'}"
        )
