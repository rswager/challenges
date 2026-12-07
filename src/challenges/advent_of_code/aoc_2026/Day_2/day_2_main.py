
class RearrangeProgram:
    waypoints: str
    current_position: int
    commands: list[str]

    def __init__(self, waypoints_in: str, program_in: str) -> None:
        self.waypoints = list(waypoints_in)
        self.program = list(program_in)
        self.current_position = 0
        self.new_program: list[str] = []

    def process_program(self) -> int:
        while len(self.program):
            next_program_step = self.calculate_next_step()
            self.new_program.append(next_program_step)
            self.program.remove(next_program_step)
            self.process_program_step(program_step_in=next_program_step)

        return self.current_position


    def process_program_step(self,program_step_in: str) -> None:
        # We start on an already consumed waypoint, so we move off it
        self.waypoints.append(self.waypoints.pop(0))
        self.current_position+=1

        # Now we keep moving until we are done
        while program_step_in != self.waypoints[0]:
            self.waypoints.append(self.waypoints.pop(0))
            self.current_position+=1


    def calculate_next_step(self) -> str:
        # we calculate our next steps by seeing where the values are in the waypoint list

        # if we have the current waypoint in the list lets jump to that since that is the biggest step.
        if self.waypoints[0] in self.program:
            return self.waypoints[0]

        # get the biggest step and then return it
        max_step: int = 0
        max_program_step: str = ''
        for program_step in set(self.program):  # only need to check 1 instance of each
            step_size = self.waypoints.index(program_step)
            if step_size > max_step:
                max_program_step = program_step
                max_step = step_size
        return max_program_step




class Program:
    waypoints: str
    current_position: int
    commands: list[str]

    def __init__(self, waypoints_in: str, program_in: str) -> None:
        self.waypoints = list(waypoints_in)
        self.program = list(program_in)
        self.current_position = 0


    def process_program_step(self, program_step_in: str) -> None:

        waypoints_step: str = self.waypoints.pop(0)
        self.waypoints.append(waypoints_step)
        self.current_position+=1

        while len(self.waypoints)>0 and program_step_in != waypoints_step:
            waypoints_step: str = self.waypoints.pop(0)
            self.waypoints.append(waypoints_step)
            self.current_position+=1

    def process_program(self) -> int:
        # move to the first step
        self.waypoints.append(self.waypoints.pop(0))
        while len(self.program)>0:
            self.process_program_step(self.program.pop(0))

        return self.current_position


if __name__ == '__main__':
    print("###################################################\n",'Part 1\n')
    waypoints = 'roygbv'
    programs = [
        'obbvb',
        'roygbv',
        'vbgyor',
        'vvvvvv',
    ]
    answers = [16, 11, 30, 35]
    for program, answer in zip(programs,answers):
        myProgram=Program(waypoints_in=waypoints, program_in=program)
        calculated_answer=myProgram.process_program()
        print(
            program if len(program)< 10 else f"{program[:10]}...",'\t',
            calculated_answer,
            'PASS' if answer == calculated_answer else f"FAIL {answer}"
        )
    quit()
    print("\n\n###################################################\n",'Part 2\n')

    waypoints = 'roygbv'
    programs = [
        'rybryb',
        'vrvbvg',
        'groovyyoyo',
        'roygbvroygbvroygbv',
    ]
    answers = [32, 33, 55, 103, 1]
    rearranged = [
        'rrbbyy',
        'rvvvbg',
        '',
        '',
    ]
    for program, answer, new_order in zip(programs,answers,rearranged):
        myReorderProgram = RearrangeProgram(waypoints_in=waypoints,program_in=program)
        calculated_answer=myReorderProgram.process_program()
        print(
            program if len(program)< 10 else f"{program[:10]}...",'\t',
            calculated_answer,
            "".join(myReorderProgram.new_program),
            new_order,
            "PASS" if answer == calculated_answer else f"FAIL {answer}",

        )
