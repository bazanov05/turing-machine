from src.machine import TuringMachine, SimulationLimitError, MachineStuckError
from src.transition import TransitionRule, TransitionTable
from src.tape import Tape
import pytest


@pytest.fixture
def sample_machine():
    # setup a transition table with deterministic and nondeterministic rules
    table = TransitionTable()
    
    # deterministic rule
    table.add_rule(TransitionRule("init", "0", "1", "R", "state1"))
    
    # nondeterministic rules (two choices for the same input)
    table.add_rule(TransitionRule("state1", "1", "0", "L", "state2"))
    table.add_rule(TransitionRule("state1", "1", "B", "R", "state3"))
    
    # initialize the machine with this populated table
    return TuringMachine(rules=table, start_state="init", max_steps=100)


@pytest.fixture
def shortest_path_machine():
    # setup a machine with two possible paths to halt state
    table = TransitionTable()
    
    # long path: takes 2 steps to reach halt
    table.add_rule(TransitionRule("init", "0", "1", "R", "long1"))
    table.add_rule(TransitionRule("long1", "_", "1", "R", "halt"))
    
    # short path: takes 1 step to reach halt
    table.add_rule(TransitionRule("init", "0", "1", "R", "halt"))
    
    return TuringMachine(rules=table, start_state="init", max_steps=100)


@pytest.fixture
def looping_machine():
    # setup a machine that loops infinitely moving right
    table = TransitionTable()
    table.add_rule(TransitionRule("init", "0", "0", "R", "init"))
    table.add_rule(TransitionRule("init", "_", "_", "R", "init"))
    
    # tight step limit to trigger error quickly during tests
    return TuringMachine(rules=table, start_state="init", max_steps=15)


def test_is_halted(sample_machine):
    assert sample_machine._is_halted("halt") is True
    assert sample_machine._is_halted("halt_accept") is True
    assert sample_machine._is_halted("halt_error") is True
    assert sample_machine._is_halted("init") is False
    assert sample_machine._is_halted("state1") is False


def test_step_deterministic(sample_machine):
    # test a single, predictable transition
    tape = Tape("00")
    results = sample_machine._step(tape, "init")

    assert len(results) == 1
    
    new_tape, new_state = results[0]

    assert new_state == "state1"

    assert new_tape.head_pos == 1
    assert new_tape.blank == "_"
    assert new_tape.read() == "0"


def test_step_nondeterministic(sample_machine):
    # test branching behavior where one state generates multiple scenarios
    tape = Tape("11")
    tape.move("R")  # look at the second symbol
    
    results = sample_machine._step(tape, "state1")

    assert len(results) == 2

    first_new_tape, first_new_state = results[0]
    second_new_tape, second_new_state = results[1]

    assert first_new_state == "state2"
    assert second_new_state == "state3"

    assert first_new_tape.blank == second_new_tape.blank

    assert first_new_tape.head_pos == 0
    assert second_new_tape.head_pos == 2

    assert first_new_tape.read() == "1"
    assert second_new_tape.read() == "_"


def test_step_no_matching_rules(sample_machine):
    tape = Tape("11")
    # there is no rule for "1" in state "init"
    results = sample_machine._step(tape, "init")
    
    assert results == []


def test_step_tape_isolation(sample_machine):
    tape = Tape("00")
    sample_machine._step(tape, "init")
    
    # original tape was not change - shows the result of work of deepcopy
    assert tape.read() == "0"
    tape.move("R")
    assert tape.read() == "0"


def test_run_deterministic_success(sample_machine):
    # test if machine successfully reaches a valid state in a straight line
    # tape: "0" -> state: "init" -> writes "1", moves "R", state: "state1"
    # sample_machine has no rules for "state1" and "_", so it will get stuck
    # add a quick rule to original table just for this run to reach halt
    sample_machine._TuringMachine__rules.add_rule(TransitionRule("state1", "_", "1", "R", "halt"))
    
    tape = Tape("0")
    path = sample_machine.run(tape)

    assert len(path) == 3  # init -> state1 -> halt
    
    last_tape, last_state = path[-1]
    assert last_state == "halt"
    assert str(last_tape) == "11_"


def test_run_bfs_finds_shortest_path(shortest_path_machine):
    # test if BFS correctly prioritizes the shortest route to halt state
    tape = Tape("0")
    path = shortest_path_machine.run(tape)

    # the shortest path is just 1 step: start node + 1 step = length 2
    assert len(path) == 2
    
    last_tape, last_state = path[-1]
    assert last_state == "halt"


def test_run_machine_stuck_error(sample_machine):
    # test if exception is raised when queue becomes empty (dead end)
    tape = Tape("11")
    # sample_machine has no rule for ("init", "1"), so it fails immediately
    
    with pytest.raises(MachineStuckError):
        sample_machine.run(tape)


def test_run_simulation_limit_error(looping_machine):
    # test if exception is raised to prevent infinite loops and memory leaks
    tape = Tape("0000")
    
    with pytest.raises(SimulationLimitError):
        looping_machine.run(tape)


def test_run_nondeterministic_drops_dead_ends(sample_machine):
    # test if BFS drops dead ends and still finds the winning path
    # sample_machine in state1 with tape "1" branches to state2 and state3
    # let's make state2 a dead end, and state3 lead to halt
    sample_machine._TuringMachine__rules.add_rule(TransitionRule("state3", "_", "1", "R", "halt"))
    
    tape = Tape("01") 
    # init -> state1 -> branches to state2 (stuck) and state3 (halt in next step)
    path = sample_machine.run(tape)
    
    last_tape, last_state = path[-1]
    assert last_state == "halt"
