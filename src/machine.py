from collections import deque
from src.transition import TransitionTable
from src.tape import Tape


class MachineStuckError(Exception):
    def __init__(self):
        info = "No possible path leads to 'halt' state"
        super().__init__(info)


class SimulationLimitError(Exception):
    def __init__(self):
        info = "Loop has made to many steps!"
        super().__init__(info)


class TuringMachine:
    def __init__(self, rules: TransitionTable, start_state: str = "init", max_steps: int = 10000):
        self.__rules = rules
        self.__start_state = start_state
        self.__max_steps = max_steps
    
    def is_halted(self, state: str) -> bool:
        return state.startswith("halt")
    
    def step(self, tape : Tape, current_state: str) -> list[tuple[Tape, str]]:
        current_symbol = tape.read()    # get current symbol (where head is looking)
        
        # get all possible steps for current state and symbol
        possible_steps = self.__rules.get_rules(current_state, current_symbol)

        all_possible_scenarios = []  # list of tuples - [(new tape, new state)]

        # for each possible state copy the tape, write a new symbol and move the head
        for possible_step in possible_steps:
            copied_tape = tape.copy()

            copied_tape.write(possible_step.new_symbol)
            copied_tape.move(possible_step.direction)

            all_possible_scenarios.append((copied_tape, possible_step.new_state))
        
        return all_possible_scenarios
