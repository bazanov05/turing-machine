from src.machine import TuringMachine, MachineStuckError, SimulationLimitError
from src.tape import Tape
from src.parser import TransitionParser
import sys


def main(args):
    if len(args) != 3:
        print("Wrong number of arguments!\n", file=sys.stderr)
        print("Usage: python main.py <initial_tape> <filename>\n", file=sys.stderr)
        sys.exit(1)
    
    tape_content, filepath_to_rules = args[1], args[2]
    try:
        tape = Tape(initial_content=tape_content)
        parser = TransitionParser(filename=filepath_to_rules)

        rules_table = parser.create_trasition_table()
        machine = TuringMachine(rules=rules_table)

        path = machine.run(tape=tape)

        for step in path:
            current_tape, current_state = step
            print(f"{current_tape.get_display()} \t{current_state}")
    except MachineStuckError as e:
        print(f"\nSimulation failed: {e}", file=sys.stderr)
        sys.exit(1)
        
    except SimulationLimitError as e:
        print(f"\nSimulation aborted: {e}", file=sys.stderr)
        sys.exit(1)
        
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e},", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv)
