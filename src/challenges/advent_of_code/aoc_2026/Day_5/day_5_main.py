import re
from enum import StrEnum
from typing import Tuple, Dict
from collections.abc import Callable
from collections import deque
from itertools import product

def parse_input(input_in: str, has_answers: bool) -> Tuple[str, list[str]]:
    if has_answers:
        answer_index = input_in.find(":",0)+1
        answer = input_in[:answer_index]
        command = input_in[answer_index:].strip().split(" ")
        return answer, command
    else:
        return None, input_in.strip().split(" ")


def get_all_product_of_n_size(command_set: str, size: int) -> list[list[str]]:
    return list(product(command_set,repeat=size))



class InstructionsPatterns(StrEnum):
    NUMBER  = r"\[[0-9]\]"
    MULT    = r"\[\*[0-9]\]"
    DIV     = r"\[/[0-9]\]"
    SWAP    = r"\[[0-9]->[0-9]\]"
    OCT     = r"\[oct\]"
    BKSP    = r"\[bksp\]"

class FancyMicrowave:
    display: str
    command_to_method: Dict[InstructionsPatterns, Callable[[str], None]] = {}

    def __init__(self):
        self.display = "0"
        self.establish_command_links()

    def establish_command_links(self) -> None:
        self.command_to_method[InstructionsPatterns.NUMBER] = self.add_number
        self.command_to_method[InstructionsPatterns.MULT] = self.multiply_number
        self.command_to_method[InstructionsPatterns.DIV] = self.divide_number
        self.command_to_method[InstructionsPatterns.SWAP] = self.swap_values
        self.command_to_method[InstructionsPatterns.OCT] = self.oct
        self.command_to_method[InstructionsPatterns.BKSP] = self.backspace

    def run_command(self, command_in: str) -> None:
        method: str
        selected_instruction: Callable[str, None]
        for instruction in InstructionsPatterns:
            if re.fullmatch(instruction, command_in):
                method = self.command_to_method.get(instruction)
                selected_instruction = instruction
                break

        if selected_instruction in(InstructionsPatterns.BKSP, InstructionsPatterns.OCT):
            method()
        else:
            method(command_in)

    def set_display(self, new_value: str):
        if len(new_value) == 0:
            self.display = "0"
        elif len(new_value) < 5:
            self.display = new_value

        return


    def add_number(self,command_in: str) -> None:
        value = command_in.replace("[","").replace("]","")
        if self.display == "0":
            self.display = ""

        new_value = self.display + value

        self.set_display(new_value)


    def multiply_number(self, command_in: str) -> None:
        value = command_in.replace("[*", "").replace("]","")
        new_value = str(int(int(self.display) * int(value)))
        self.set_display(new_value)

    def divide_number(self, command_in: str) -> None:
        value = command_in.replace("[/", "").replace("]","")
        new_value = str(int(int(self.display)/int(value)))
        self.set_display(new_value)


    def swap_values(self, command_in: str) -> None:
        range_values = command_in.replace("[", "").replace("]","").split("->")
        new_value = self.display.replace(range_values[0],range_values[1])
        self.set_display(new_value)

    def oct(self):
        new_value = str(oct(int(self.display))[2:])
        self.set_display(new_value)

    def backspace(self):
        new_value = self.display[0:-1]
        self.set_display(new_value)


if __name__ == "__main__":
    #my_commands = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    my_commands = "[4] [*9] [6] [/2] [1->9] [*7] [0->9] [oct] [bksp]"
    answer, command_set = parse_input(my_commands, False)

    every_perm = []
    for size in range(1,4):
        every_perm = every_perm + get_all_product_of_n_size(command_set,size)


    # Part 1 every product
    distinct_list = set()
    for each in every_perm:
        microwave = FancyMicrowave()
        for command in each:
            microwave.run_command(command)
        final_number = int(microwave.display)
        distinct_list.add(final_number)
    #print(distinct_list)
    print(sum(distinct_list))


    # Part 2 Get all possible combinations # BFS
    visited: set[int] = set()

    q = deque()
    q.append(0)
    microwave: FancyMicrowave = FancyMicrowave()

    while q:
        # get our next thing to check
        curr: int = q.popleft()

        # visit all our neighbors
        for command in command_set:
            microwave.set_display(str(curr))
            microwave.run_command(command)
            new_value = int(microwave.display)
            if new_value not in visited:
                visited.add(new_value)
                q.append(new_value)

    print(sum(visited))







