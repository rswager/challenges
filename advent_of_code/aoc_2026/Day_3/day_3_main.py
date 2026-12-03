from typing import Tuple

def parse_input(input_in: str)-> list[list[str]]:
    return [list(each) for each in input_in.split('\n')]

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

    def square_fits(self, size) -> bool:
        # First let's check if our current size fits
        row_size, column_size = len(self.input_mesh), len(self.input_mesh[0])
        if self.current_position[0]+size >= row_size or self.current_position[1]+size >= column_size:
            return False
        return True

    def square_exits(self, size) -> bool:
        tl_corner: str = self.input_mesh[self.current_position[0]][self.current_position[1]]
        tr_corner: str = self.input_mesh[self.current_position[0]][self.current_position[1]+size]
        bl_corner: str = self.input_mesh[self.current_position[0]+size][self.current_position[1]]
        br_corner: str = self.input_mesh[self.current_position[0]+size][self.current_position[1]+size]

        return tl_corner == tr_corner == bl_corner == br_corner == self.tree_mesh

    def count_squares(self) -> int:
        counter = 0
        for row in range(len(self.input_mesh)):
            for col in range(len(self.input_mesh[0])):
                # update our position
                self.current_position = (row, col)
                size = 1
                while self.square_fits(size):
                    counter += 1 if self.square_exits(size) else 0
                    size += 1

        return counter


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
        'my_input'
    ]
    answers: list[int] = [
        1,1,1,1,2,2,2,2,5,30,357
    ]

    for filename,answer in zip(shape_files, answers):
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        my_counter = SquareCounter(mesh_in=content)
        count_answer = my_counter.count_squares()
        print(
            f"{filename} -> count {count_answer} expected {answer} result {'PASS' if count_answer == answer else 'FAIL'}"
        )




