from typing import Tuple, List
from unittest import skip


def parse_input(input_in: str)-> list[list[str]]:
    return [list(each) for each in input_in.split('\n')]

class Square:
    tl_corner_position: Tuple[int, int]
    tr_corner_position: Tuple[int, int]
    br_corner_position: Tuple[int, int]
    bl_corner_position: Tuple[int, int]

    def rotate_square(self):
        self.tl_corner_position = (self.tl_corner_position[0], self.tl_corner_position[1]+1)
        self.tr_corner_position = (self.tr_corner_position[0]+1, self.tr_corner_position[1])
        self.br_corner_position = (self.br_corner_position[0], self.br_corner_position[1]-1)
        self.bl_corner_position = (self.bl_corner_position[0]-1, self.bl_corner_position[1])

    def set_square(self, size: int, current_position: Tuple[int, int]):
        self.tl_corner_position: Tuple[int, int] = current_position
        self.tr_corner_position: Tuple[int, int] = (current_position[0], current_position[1]+size)
        self.br_corner_position: Tuple[int, int] = (current_position[0]+size, current_position[1]+size)
        self.bl_corner_position: Tuple[int, int] = (current_position[0]+size, current_position[1])

class SquareCounter:
    input_mesh: list[list[str]]
    square_count: int
    current_position: Tuple[int,int]
    tree_mesh: str

    def __init__(self, mesh_in: str):
        self.input_mesh = parse_input(mesh_in)
        self.square_count = 0
        self.current_position = (0,0)
        self.tree_mesh = '#'
        self.squareObj: Square = Square()

    def square_fits(self, size) -> bool:
        # First let's check if our current size fits
        row_size, column_size = len(self.input_mesh), len(self.input_mesh[0])
        if self.current_position[0]+size >= row_size or self.current_position[1]+size >= column_size:
            return False
        return True

    def square_exists(self) -> bool:
        tl_corner: str = self.input_mesh[self.squareObj.tl_corner_position[0]][self.squareObj.tl_corner_position[1]]
        tr_corner: str = self.input_mesh[self.squareObj.tr_corner_position[0]][self.squareObj.tr_corner_position[1]]
        br_corner: str = self.input_mesh[self.squareObj.br_corner_position[0]][self.squareObj.br_corner_position[1]]
        bl_corner: str = self.input_mesh[self.squareObj.bl_corner_position[0]][self.squareObj.bl_corner_position[1]]

        return tl_corner == tr_corner == bl_corner == br_corner == self.tree_mesh

    def count_squares(self, include_rotated_sqares:bool = False) -> int:
        counter = 0
        for row in range(len(self.input_mesh)):
            for col in range(len(self.input_mesh[0])):
                # update our position
                self.current_position = (row, col)
                size = 1
                while self.square_fits(size):
                    counter += self.count_possible_combinations(size=size, count_rotated_squares=include_rotated_sqares)
                    size += 1

        return counter

    def count_possible_combinations(self, size, count_rotated_squares: bool) -> int:
        squares_counted: int = 0
        # our start position
        self.squareObj.set_square(size=size, current_position=self.current_position)

        # if our size is < 2 we cannot rotate
        if size < 2:
            squares_counted += 1 if self.square_exists() else 0
        else:
            # count the rotations
            if count_rotated_squares:
                for rotations in range(size):
                    self.squareObj.rotate_square()
                    squares_counted += 1 if self.square_exists() else 0
            # Just count the square without rotation
            else:
                squares_counted += 1 if self.square_exists() else 0





        return squares_counted

if __name__ == '__main__':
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
    answers: list[int] = [
        1,1,1,1,2,2,2,2,5,30,357,1,1,1,6,6,5,196,1588
    ]
    include_rotation: list[bool] = [
        False, False, False, False, False, False, False, False, False, False, False,
        True, True, True, True, True, True, True, True
    ]

    for filename,answer,rotate in zip(shape_files, answers, include_rotation):
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        my_counter = SquareCounter(mesh_in=content)
        count_answer = my_counter.count_squares(include_rotated_sqares=rotate)
        print(
            f"{filename} -> rotation {rotate} " \
            f"count {count_answer} expected {answer} result {'PASS' if count_answer == answer else 'FAIL'}"
        )




