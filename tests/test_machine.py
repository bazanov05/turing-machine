from src.machine import TuringMachine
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


def test_is_halted(sample_machine):
    assert sample_machine.is_halted("halt") is True
    assert sample_machine.is_halted("halt_accept") is True
    assert sample_machine.is_halted("halt_error") is True
    assert sample_machine.is_halted("init") is False
    assert sample_machine.is_halted("state1") is False


def test_step_deterministic(sample_machine):
    # test a single, predictable transition
    tape = Tape("00")
    results = sample_machine.step(tape, "init")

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
    
    results = sample_machine.step(tape, "state1")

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
    results = sample_machine.step(tape, "init")
    
    assert results == []


def test_step_tape_isolation(sample_machine):
    tape = Tape("00")
    sample_machine.step(tape, "init")
    
    # original tape was not change - shows the result of work of deepcopy
    assert tape.read() == "0"
    tape.move("R")
    assert tape.read() == "0"
