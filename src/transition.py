from dataclasses import dataclass

@dataclass(frozen=True)     # rule cannot change after being created
class TransitionRule:
    """Represents a single transition rule for a Turing machine."""
    current_state: str
    current_symbol: str
    new_symbol: str
    direction: str
    new_state: str


class TransitionTable:
    """Stores and manages transition rules for a Turing machine, supporting nondeterminism."""

    def __init__(self):
        """Initializes an empty transition table."""
        self.__rules = {}

    def add_rule(self, rule: TransitionRule) -> None:
        """Adds a transition rule to the table, appending it if the state-symbol key already exists."""
        if (rule.current_state, rule.current_symbol) in self.__rules:
            # if there is a rule for this combination of state and symbol - append new rule to the list
            self.__rules[(rule.current_state, rule.current_symbol)].append(rule)
        else:
            # otherwise create a new list with this rule
            self.__rules[(rule.current_state, rule.current_symbol)] = [rule]

    def get_rules(self, state: str, symbol: str) -> list[TransitionRule]:
        """Returns a list of all matching transition rules for the given state and symbol configuration."""
        if (state, symbol) in self.__rules:
            return self.__rules[(state, symbol)]

        return []
    