from collections import deque
from src.transition import TransitionTable
from src.tape import Tape


class MachineStuckError(Exception):
    """Exception raised when the queue is empty and no path leads to a halt state."""
    def __init__(self):
        info = "No possible path leads to 'halt' state"
        super().__init__(info)


class SimulationLimitError(Exception):
    """Exception raised when the simulation exceeds the maximum allowed step limit."""
    def __init__(self):
        info = "Loop has made to many steps!"
        super().__init__(info)


class TuringMachine:
    """A nondeterministic Turing Machine simulator that explores execution paths using BFS."""

    def __init__(self, rules: TransitionTable, start_state: str = "init", max_steps: int = 10000):
        """Initializes the machine with transition rules, a start state, and a step limit."""
        self.__rules = rules
        self.__start_state = start_state
        self.__max_steps = max_steps
    
    def _is_halted(self, state: str) -> bool:
        """Checks if the given state name signifies a termination state."""
        return state.startswith("halt")
    
    def _step(self, tape: Tape, current_state: str) -> list[tuple[Tape, str]]:
        """Generates all possible next configurations (tape copies and states) for the current input."""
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

    def run(self, tape: Tape) -> list[tuple[Tape, str]]:
        """Executes the BFS simulation and returns the shortest history of configurations leading to halt.

        Raises:
            SimulationLimitError: If the execution step count exceeds max_steps.
            MachineStuckError: If all execution paths end up in a dead end.
        """
        queue = deque()     # queue of scenarios

        queue.append([(tape, self.__start_state)])

        iterations_made = 0     # to catch the infinity loop

        while queue:
            current_scenario = queue.popleft()
            current_tape, current_state = current_scenario[-1]

            if self._is_halted(current_state):
                return current_scenario
            
            iterations_made += 1
            if iterations_made >= self.__max_steps:
                raise SimulationLimitError  # if we made many steps and still have not found 'halt' state - we are stuck
            
            # get all possible scenarious for current tape and state 
            new_possible_scenarios = self._step(current_tape, current_state)

            # for every possible step copy our curr scenario and add to it new step to make new scenario
            for (new_tape, new_state) in new_possible_scenarios:
                scenario = current_scenario.copy()
                scenario.append((new_tape, new_state))
                queue.append(scenario)
            
        # if the queue becomes empty and still 'halt' was not found
        # it means that none of the scenarios lead to 'halt' state
        raise MachineStuckError
    