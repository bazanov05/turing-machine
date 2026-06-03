import pytest
from src.tape import Tape


def test_tape_initialization():
    # Test normal initialization and properties
    tape = Tape("101", 0, "_")
    assert tape.head_pos == 0
    assert tape.blank == "_"
    assert tape.read() == "1"


def test_tape_read_blank():
    # Test reading outside of initialized content (edge case)
    tape = Tape("1", 0)
    tape.move("L")
    assert tape.read() == "_"


def test_tape_write():
    # Test overwriting existing symbol and writing to a new blank cell
    tape = Tape("0", 0)
    tape.write("1")
    assert tape.read() == "1"
    tape.move("R")
    tape.write("X")
    assert tape.read() == "X"


def test_tape_move():
    # Test all movement directions
    tape = Tape("1", 0)
    tape.move("R")
    assert tape.head_pos == 1
    tape.move("L")
    assert tape.head_pos == 0
    tape.move("*")
    assert tape.head_pos == 0


def test_tape_str_basic():
    # Test string representation within initial boundaries
    tape = Tape("101")
    assert str(tape) == "101"


def test_tape_str_out_of_bounds():
    # Test string representation when head is outside known cells (edge case)
    tape = Tape("1")
    tape.move("L")
    assert str(tape) == "_1"
    tape.move("R")
    tape.move("R")
    assert str(tape) == "_1_"


def test_tape_copy():
    # Test deep copy creation and independence from original object
    original = Tape("10")
    original.move("R")
    
    copied = original.copy()
    copied.write("X")
    copied.move("R")
    
    assert original.read() == "0"
    assert original.head_pos == 1
    assert copied.read() == "_"
    assert copied.head_pos == 2


def test_tape_get_display():
    # Test proper rendering of the caret pointer, including negative offsets
    tape = Tape("10")
    assert tape.get_display() == "10\n^ "
    
    tape.move("R")
    assert tape.get_display() == "10\n ^"
    
    tape.move("L")
    tape.move("L")
    assert tape.get_display() == "_10\n^  "
    