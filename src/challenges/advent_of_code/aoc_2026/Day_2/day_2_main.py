"""
Day 2: a ring of colored waypoints ('roygbv') and a program (a string of colors to visit).
The goal is to count how many single steps around the ring it takes to run the whole program.

Think of the waypoints like a dial: every step spins the ring one position, and the item at
the front of the list is "where we are standing". We model that with a list where
`waypoints.append(waypoints.pop(0))` moves the front item to the back (one step around).

Part 1 (class Program): visit the program's colors in the order given.
Part 2 (class RearrangeProgram): the program's colors may be visited in any order, so we pick
    the order ourselves (see calculate_next_step).
"""

class RearrangeProgram:
    """Part 2: runs a program but chooses the order of the steps itself."""
    waypoints: list[str]
    current_position: int

    def __init__(self, waypoints_in: str, program_in: str) -> None:
        # list("roygbv") -> ['r','o','y','g','b','v'] so we can pop/append items on it
        self.waypoints = list(waypoints_in)
        # the steps still waiting to be run
        self.program = list(program_in)
        # total number of single steps taken around the ring so far (this is the answer)
        self.current_position = 0
        # the order in which we ended up running the steps
        self.new_program: list[str] = []

    def process_program(self) -> int:
        """Run every step (in the order we choose) and return the total steps taken."""
        # keep going until every step in the program has been used up
        while len(self.program):
            # decide which remaining step to run next
            next_program_step = self.calculate_next_step()
            # remember the order we picked
            self.new_program.append(next_program_step)
            # .remove() deletes the FIRST matching item, so repeats are used one at a time
            self.program.remove(next_program_step)
            # actually spin the ring to that step (this updates current_position)
            self.process_program_step(program_step_in=next_program_step)

        return self.current_position


    def process_program_step(self,program_step_in: str) -> None:
        """Spin the ring until program_step_in is at the front, counting each step."""
        # We start on an already consumed waypoint, so we move off it
        # (front item goes to the back, and that move costs one step)
        self.waypoints.append(self.waypoints.pop(0))
        self.current_position+=1

        # Now we keep moving until we are done
        # (stop as soon as the front of the ring is the color we want)
        while program_step_in != self.waypoints[0]:
            self.waypoints.append(self.waypoints.pop(0))
            self.current_position+=1


    def calculate_next_step(self) -> str:
        """Pick which of the remaining steps to run next."""
        # we calculate our next steps by seeing where the values are in the waypoint list

        # if we have the current waypoint in the list lets jump to that since that is the biggest step.
        # (we are standing on it already, so running it first means we don't have to travel there later)
        if self.waypoints[0] in self.program:
            return self.waypoints[0]

        # get the biggest step and then return it
        # (the "step size" of a color is its index in the ring: how far ahead of us it is.
        #  We pick the remaining color that is furthest ahead.)
        max_step: int = 0
        max_program_step: str = ''
        for program_step in set(self.program):  # only need to check 1 instance of each
            step_size = self.waypoints.index(program_step)
            if step_size > max_step:
                max_program_step = program_step
                max_step = step_size
        return max_program_step




class Program:
    """Part 1: runs the program's steps in the exact order they were given."""
    waypoints: list[str]
    current_position: int

    def __init__(self, waypoints_in: str, program_in: str) -> None:
        # same setup as RearrangeProgram: the ring as a list, the steps as a list, 0 steps taken
        self.waypoints = list(waypoints_in)
        self.program = list(program_in)
        self.current_position = 0


    def process_program_step(self, program_step_in: str) -> None:
        """Spin the ring until we land on program_step_in, counting each step."""

        # take the front item off and put it on the back: one step around the ring
        waypoints_step: str = self.waypoints.pop(0)
        self.waypoints.append(waypoints_step)
        self.current_position+=1

        # keep stepping until the item we just moved is the color we are looking for.
        # NOTE: this compares the item we just MOVED (waypoints_step), whereas
        # RearrangeProgram compares the item now at the FRONT (waypoints[0]).
        while len(self.waypoints)>0 and program_step_in != waypoints_step:
            waypoints_step: str = self.waypoints.pop(0)
            self.waypoints.append(waypoints_step)
            self.current_position+=1

    def process_program(self) -> int:
        """Run every step in order and return the total steps taken."""
        # move to the first step
        # (we start standing on the first waypoint; this moves off it WITHOUT counting a step)
        self.waypoints.append(self.waypoints.pop(0))
        # pop(0) takes the next step off the front of the program, so we run them in order
        while len(self.program)>0:
            self.process_program_step(self.program.pop(0))

        return self.current_position


if __name__ == '__main__':
    print("###################################################\n",'Part 1\n')
    # the ring of colors: red, orange, yellow, green, blue, violet
    waypoints = 'roygbv'
    # the example programs to try
    programs = [
        'obbvb',
        'roygbv',
        'vbgyor',
        'vvvvvv',
    ]
    # the expected step count for each program above (same order)
    answers = [16, 11, 30, 35]
    # zip pairs each program with its expected answer
    for program, answer in zip(programs,answers):
        my_program=Program(waypoints_in=waypoints, program_in=program)
        calculated_answer=my_program.process_program()
        # print a shortened name (first 10 chars + "...") for long programs, then the result
        # and PASS if it matches the expected answer, otherwise FAIL plus what was expected
        print(
            program if len(program)< 10 else f"{program[:10]}...",'\t',
            calculated_answer,
            'PASS' if answer == calculated_answer else f"FAIL {answer}"
        )

    print("\n\n###################################################\n",'Part 2\n')

    waypoints = 'roygbv'
    programs = [
        'rybryb',
        'vrvbvg',
        'groovyyoyo',
        'roygbvroygbvroygbv',
    ]
    # expected step counts (note: this list has 5 entries but there are only 4 programs,
    # and zip() stops at the shortest list, so the last answer is never used)
    answers = [32, 33, 55, 103, 1]
    # the order the steps are expected to be rearranged into ('' = not filled in yet)
    rearranged = [
        'rrbbyy',
        'rvvvbg',
        '',
        '',
    ]
    for program, answer, new_order in zip(programs,answers,rearranged):
        my_reorder_program = RearrangeProgram(waypoints_in=waypoints,program_in=program)
        calculated_answer=my_reorder_program.process_program()
        # prints: short program name, steps taken, the order we chose, the order expected,
        # then PASS/FAIL against the expected step count
        print(
            program if len(program)< 10 else f"{program[:10]}...",'\t',
            calculated_answer,
            "".join(my_reorder_program.new_program),
            new_order,
            "PASS" if answer == calculated_answer else f"FAIL {answer}",

        )
