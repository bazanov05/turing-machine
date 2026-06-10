# Nondeterministic Turing Machine Simulator

A Python implementation of a nondeterministic Turing Machine (NTM) simulator that uses BFS to explore execution paths and find the shortest path to a halting state.

## Features

* **Nondeterministic Support**: Handles multiple possible transitions for the same state-symbol pair.
* **BFS Simulation**: Uses Breadth-First Search to guarantee the shortest accepting path.
* **Infinite Tape**: Implemented with `defaultdict` for dynamic extension in both directions.
* **Visual Output**: Displays tape state with head position (`^`) at each step.
* **Error Handling**:

  * `MachineStuckError`: No path leads to a `halt` state.
  * `SimulationLimitError`: Exceeds maximum step limit (prevents infinite loops).
* **Rule Parsing**: Loads transition rules from simple text files.
* **Object-Oriented Design**: Clean separation of concerns with classes for Tape, Rules, Parser, and Machine.

## Project Structure

```text
.
├── src/
│   ├── machine.py          # TuringMachine class with BFS simulation
│   ├── tape.py             # Infinite tape implementation
│   ├── transition.py       # TransitionRule and TransitionTable
│   ├── parser.py           # Transition rule file parser
│   └── main.py             # CLI entry point
├── examples/               # Example Turing machines (rules files)
├── tests/                  # Unit tests (pytest)
├── attachments/            # Project artifacts and report
└── README.md
```

## Installation & Usage

### Prerequisites

* Python 3.8+

### Running the Simulator

```bash
python -m src.main <initial_tape> <rules_file>
```

Example:

```bash
python -m src.main 101110 examples/trzy_jedynki.txt
```

### Output Format

Each line shows:

* Tape content (with blanks as `_`)
* Head position indicator (`^`)
* Current state

## Transition Rules File Format

Each line in the rules file follows this format:

```text
current_state current_symbol new_symbol direction new_state
```

* `direction`: `L` (left), `R` (right), or `*` (stay)
* Halting states: Any state starting with `halt` (e.g., `halt`, `halt_accept`)

## Class Diagram (UML)

```text
TuringMachine
-rules: TransitionTable
-max_steps: int
+run(tape: Tape) : list

TransitionTable
-rules: dict
+add_rule(rule)
+get_rules(state, sym) : list

Tape
-cells: defaultdict
-head_pos: int
+read() : str
+write(sym)
+move(dir)
+copy() : Tape
+get_display() : str

TransitionRule
-current_state
-current_symbol
-new_symbol
-direction
-new_state

TransitionParser
-filename: str
+create_transition_table() : TransitionTable
```

Relationships:

* `TuringMachine` uses `TransitionTable`
* `TransitionParser` builds `TransitionTable`
* `TransitionRule` objects are contained in `TransitionTable`
* `Tape` is modified by `TuringMachine`

## Core Components

### Tape

* Infinite in both directions using `collections.defaultdict`.
* Supports deep copying for nondeterministic branching.
* Visual display with head pointer.

### TransitionTable

* Dictionary-based lookup: key = `(state, symbol)`.
* Supports nondeterminism by storing lists of rules.

### TuringMachine

* BFS using `collections.deque` to explore all paths.
* Tracks full history of configurations to return the shortest successful path.
* Safe against infinite loops via step limit.

### Parser

* Reads rules from text files.
* Validates format and handles file errors gracefully.

## Experiments & Examples

The implementation was tested with several custom Turing machines:

### 1. Three Consecutive Ones (`trzy_jedynki.txt`)

* Accepts strings containing `"111"` substring.
* Rejects otherwise.

### 2. Even Number of Zeros (`parzyste_zera.txt`)

* Accepts if the total count of zeros is even.

### 3. Bitwise Negation (`negacja.txt`)

* Flips all bits (`0 ↔ 1`) while moving right.

### 4. Binary Increment (`inkrementacja_binarna.txt`)

* Adds `1` to a binary number.

### 5. Suffix "01" Detection (`detekcja_sufiksu_01.txt`)

* Nondeterministic machine that nondeterministically decides when to start checking the suffix.

## Testing

Comprehensive unit tests cover:

* Tape operations (move, write, copy, negative indices).
* Parser error handling (invalid files, malformed rules).
* Machine behavior:

  * Shortest path selection via BFS.
  * Dead-end isolation in nondeterministic graphs.
  * Proper exception raising for stuck/limit cases.

Tests use the `pytest` framework.

## Limitations

* Memory-intensive for highly nondeterministic machines due to storing full path histories.
* Step limit prevents infinite computation but may abort complex valid machines.

## Conclusion

This simulator demonstrates robust handling of nondeterministic Turing machines through systematic state space exploration. The BFS approach ensures optimality and reliability, making it suitable for educational purposes and experimentation with theoretical computation models.

Project developed as part of a Turing Machine implementation assignment.
