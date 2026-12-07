"""
Day 5: a "fancy microwave" with a small display and a set of buttons ([5], [*3], [oct], ...).
Pressing buttons changes the number on the display.

Approach:
    - FancyMicrowave models the display and each button as a method.
    - Each button is written as text like "[*9]". A regex pattern per button type
      (InstructionsPatterns) is used to work out which method to call.
    Part 1: try every sequence of 1 to 3 buttons and sum the distinct final display values.
    Part 2: breadth first search (BFS) from 0 to find every display value reachable at all,
            and sum them.
"""
import re
from enum import StrEnum
from typing import Tuple, Dict
from collections.abc import Callable
from collections import deque
from itertools import product

def parse_input(input_in: str, has_answers: bool) -> Tuple[str, list[str]]:
    """Split a line into (answer, list of button commands).

    If has_answers is True the line looks like "<answer>: [4] [*9] ..." and the text up to and
    including the ':' is returned as the answer. If False the whole line is commands and the
    answer is None.
    """
    if has_answers:
        # find(":") gives the index of the colon; +1 so the colon itself is included in the answer
        answer_index = input_in.find(":",0)+1
        # everything before that point is the answer
        answer = input_in[:answer_index]
        # everything after it is the commands, split on spaces into one string per button
        command = input_in[answer_index:].strip().split(" ")
        return answer, command
    else:
        return None, input_in.strip().split(" ")


def get_all_product_of_n_size(command_set: str, size: int) -> list[list[str]]:
    """Return every ordered sequence of `size` commands (repeats allowed).

    product(items, repeat=2) over ['a','b'] gives ('a','a'), ('a','b'), ('b','a'), ('b','b').
    (The items come back as tuples, even though the type hint says lists.)
    """
    return list(product(command_set,repeat=size))



class InstructionsPatterns(StrEnum):
    """One regex per button type. StrEnum members are strings, so they can be used as patterns.

    In regex: \\[ and \\] match literal square brackets, [0-9] matches one digit.
    """
    NUMBER  = r"\[[0-9]\]"          # [5]    -> type a digit
    MULT    = r"\[\*[0-9]\]"        # [*3]   -> multiply the display
    DIV     = r"\[/[0-9]\]"         # [/2]   -> divide the display
    SWAP    = r"\[[0-9]->[0-9]\]"   # [1->9] -> replace one digit with another
    OCT     = r"\[oct\]"            # [oct]  -> convert to octal
    BKSP    = r"\[bksp\]"           # [bksp] -> backspace

class FancyMicrowave:
    display: str
    # NOTE: this dict is created once on the class, so every FancyMicrowave shares the same one.
    # It works here because each instance fills it with the same entries, but the stored methods
    # belong to whichever instance was created last.
    command_to_method: Dict[InstructionsPatterns, Callable[[str], None]] = {}

    def __init__(self):
        # the display starts showing "0" (kept as a string so digits can be added to it)
        self.display = "0"
        self.establish_command_links()

    def establish_command_links(self) -> None:
        """Connect each button pattern to the method that carries it out."""
        self.command_to_method[InstructionsPatterns.NUMBER] = self.add_number
        self.command_to_method[InstructionsPatterns.MULT] = self.multiply_number
        self.command_to_method[InstructionsPatterns.DIV] = self.divide_number
        self.command_to_method[InstructionsPatterns.SWAP] = self.swap_values
        self.command_to_method[InstructionsPatterns.OCT] = self.oct
        self.command_to_method[InstructionsPatterns.BKSP] = self.backspace

    def run_command(self, command_in: str) -> None:
        """Work out which button the text is, then call the matching method."""
        method: Callable[..., None]
        selected_instruction: InstructionsPatterns
        # check each button pattern in turn. fullmatch means the WHOLE text must fit the pattern.
        for instruction in InstructionsPatterns:
            if re.fullmatch(instruction, command_in):
                # remember the method for this pattern, and which pattern it was, then stop looking
                method = self.command_to_method.get(instruction)
                selected_instruction = instruction
                break
        # NOTE: if no pattern matches, `selected_instruction` is never set and the next line
        # raises an UnboundLocalError.

        # [oct] and [bksp] take no value, so they are called with no arguments.
        # The other buttons need the command text so they can read their digit(s).
        if selected_instruction in(InstructionsPatterns.BKSP, InstructionsPatterns.OCT):
            method()
        else:
            method(command_in)

    def set_display(self, new_value: str):
        """Update the display, following the microwave's rules."""
        # an empty display shows "0"
        if len(new_value) == 0:
            self.display = "0"
        # the display only fits fewer than 5 characters. A longer value is ignored and
        # the display keeps whatever it was showing.
        elif len(new_value) < 5:
            self.display = new_value


    def add_number(self,command_in: str) -> None:
        """[5]: type a digit onto the end of the display."""
        # strip the brackets so "[5]" becomes "5"
        value = command_in.replace("[","").replace("]","")
        # typing onto a lone "0" replaces it ("0" + "5" would otherwise show "05")
        if self.display == "0":
            self.display = ""

        new_value = self.display + value

        self.set_display(new_value)


    def multiply_number(self, command_in: str) -> None:
        """[*3]: multiply the display by a digit."""
        # "[*3]" -> "3"
        value = command_in.replace("[*", "").replace("]","")
        # the display is text, so convert to int, multiply, then back to text
        new_value = str(int(int(self.display) * int(value)))
        self.set_display(new_value)

    def divide_number(self, command_in: str) -> None:
        """[/2]: divide the display by a digit, dropping any remainder."""
        # "[/2]" -> "2"
        value = command_in.replace("[/", "").replace("]","")
        # "/" gives a decimal, and int() chops the decimal part off (7 / 2 = 3.5 -> 3)
        new_value = str(int(int(self.display)/int(value)))
        self.set_display(new_value)


    def swap_values(self, command_in: str) -> None:
        """[1->9]: replace every 1 on the display with a 9."""
        # "[1->9]" -> strip brackets -> "1->9" -> split on "->" -> ["1", "9"]
        range_values = command_in.replace("[", "").replace("]","").split("->")
        # str.replace swaps EVERY occurrence of the first digit for the second
        new_value = self.display.replace(range_values[0],range_values[1])
        self.set_display(new_value)

    def oct(self):
        """[oct]: show the display's number in octal (base 8)."""
        # oct(8) is the string '0o10'; [2:] drops the leading '0o' so only the digits remain
        new_value = str(oct(int(self.display))[2:])
        self.set_display(new_value)

    def backspace(self):
        """[bksp]: delete the last character on the display."""
        # [0:-1] keeps everything except the last character. If that leaves nothing,
        # set_display turns the empty string into "0".
        new_value = self.display[0:-1]
        self.set_display(new_value)


if __name__ == "__main__":
    #my_commands = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    # the buttons we are allowed to press (the commented line above is a smaller set)
    my_commands = "[4] [*9] [6] [/2] [1->9] [*7] [0->9] [oct] [bksp]"
    _, command_set = parse_input(my_commands, False)

    # build every possible sequence of 1, 2 and 3 button presses.
    # range(1,4) is 1, 2, 3 (the end is not included).
    every_sequence = []
    for size in range(1,4):
        every_sequence = every_sequence + get_all_product_of_n_size(command_set,size)


    # Part 1 every product
    # a set only keeps distinct values, so different sequences that end on the same number count once
    distinct_values = set()
    for each in every_sequence:
        # a fresh microwave per sequence, so each one starts from "0"
        microwave = FancyMicrowave()
        for command in each:
            microwave.run_command(command)
        final_number = int(microwave.display)
        distinct_values.add(final_number)
    #print(distinct_values)
    print(sum(distinct_values))


    # Part 2 Get all possible combinations # BFS
    # BFS (breadth first search) explores outward from a start: handle everything one button
    # press away, then everything two presses away, and so on. A queue keeps the order and
    # a visited set stops us from exploring the same value twice.
    # visited: every display value we have found so far
    visited: set[int] = set()

    # q: display values still waiting to be explored. Start from 0, the starting display.
    # (0 itself is not in `visited` unless a button press reaches it, and it adds nothing to the sum.)
    q = deque()
    q.append(0)
    microwave: FancyMicrowave = FancyMicrowave()

    while q:
        # get our next thing to check
        # (popleft takes from the front of the queue, so the oldest value goes first)
        curr: int = q.popleft()

        # visit all our neighbors
        # a "neighbor" is the value you get by pressing any one button from this display
        for command in command_set:
            # put the microwave into the state we are exploring, then press one button
            microwave.set_display(str(curr))
            microwave.run_command(command)
            new_value = int(microwave.display)
            # only queue values we have not seen before, so the search eventually runs out
            if new_value not in visited:
                visited.add(new_value)
                q.append(new_value)

    # the sum of every display value reachable by any number of button presses
    print(sum(visited))
