import pytest
from src.transition import TransitionRule, TransitionTable


def test_transition_rule_initialization():
    # Test if the dataclass correctly assigns all attributes in the specified order
    rule = TransitionRule("init", "0", "1", "R", "next_state")
    
    assert rule.current_state == "init"
    assert rule.current_symbol == "0"
    assert rule.new_symbol == "1"
    assert rule.direction == "R"
    assert rule.new_state == "next_state"


def test_transition_table_get_empty():
    # Test retrieving rules from a newly created, empty table (should return an empty list)
    table = TransitionTable()
    rules = table.get_rules("init", "0")
    
    assert rules == []


def test_transition_table_add_single_rule():
    # Test adding and successfully retrieving a single transition rule
    table = TransitionTable()
    rule = TransitionRule("init", "0", "1", "R", "state1")
    
    table.add_rule(rule)
    rules = table.get_rules("init", "0")
    
    assert len(rules) == 1
    assert rules[0] == rule


def test_transition_table_nondeterminism():
    # Test adding multiple rules for the exact same state and symbol (nondeterministic machine behavior)
    table = TransitionTable()
    rule1 = TransitionRule("init", "0", "1", "R", "state1")
    rule2 = TransitionRule("init", "0", "0", "L", "state2")
    
    table.add_rule(rule1)
    table.add_rule(rule2)
    rules = table.get_rules("init", "0")
    
    assert len(rules) == 2
    assert rule1 in rules
    assert rule2 in rules


def test_transition_table_independent_states():
    # Test that adding rules for different states or symbols does not cause interference
    table = TransitionTable()
    rule_a = TransitionRule("stateA", "1", "0", "R", "stateB")
    rule_b = TransitionRule("stateX", "1", "1", "L", "stateY")
    
    table.add_rule(rule_a)
    table.add_rule(rule_b)
    
    rules_a = table.get_rules("stateA", "1")
    rules_b = table.get_rules("stateX", "1")
    
    assert len(rules_a) == 1
    assert rules_a[0] == rule_a
    assert len(rules_b) == 1
    assert rules_b[0] == rule_b


def test_transition_table_missing_rule():
    # Test retrieving rules for a configuration that does not exist in a populated table
    table = TransitionTable()
    rule = TransitionRule("init", "0", "1", "R", "state1")
    
    table.add_rule(rule)
    rules = table.get_rules("init", "1")
    
    assert rules == []
    