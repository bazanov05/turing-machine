from collections import defaultdict

class Tape:
    """Represents an infinite Turing machine tape."""

    def __init__(self, initial_content: str, head_pos: int = 0, blank: str = "_"):
        """Initializes the tape with starting content, head position, and a blank symbol."""
        self.__head_pos = head_pos

        self.__cells = defaultdict(lambda: blank)   # make blank a default value in dict 
        for index in range(len(initial_content)):
            self.__cells[index] = initial_content[index]
        
        self.__blank = blank

    def read(self) -> str:
        """Returns the symbol currently under the head."""
        return self.__cells[self.__head_pos]
    
    def write(self, symbol: str):
        """Writes the specified symbol at the current head position."""
        self.__cells[self.__head_pos] = symbol

    def move(self, direction: str):
        """Moves the head left ('L'), right ('R'), or keeps it in place ('*')."""
        match direction:
            case "L":
                self.__head_pos -= 1    # move to Left = head - 1
            case "R":
                self.__head_pos += 1    # move to the Right = head + 1
            case _:     # default case - do not move
                pass

    def __str__(self) -> str:
        """Returns a string representation of the recorded tape segment."""
        result = ""

        # we want to show the symbols in order the are on the tape
        # not in the order they were added to __cells (handle negative indeces)
        all_indeces = list(self.__cells.keys()) + [self.__head_pos]
        min_index = min(all_indeces)
        max_index = max(all_indeces)

        for index in range(min_index, max_index + 1):
            result += self.__cells[index]

        return result
    
    @property
    def head_pos(self) -> int:
        """Returns the current absolute index of the head position."""
        return self.__head_pos
    
    @property
    def blank(self) -> str:
        """Returns the character used as the blank symbol."""
        return self.__blank

    def copy(self) -> 'Tape':
        """
        Creates and returns an independent copy of the tape object,
        used when BFS has more than one scenario for some node.
        """
        tape_copy = Tape("")

        tape_copy.__cells = self.__cells.copy()
        tape_copy.__head_pos = self.__head_pos

        return tape_copy
    
    def get_display(self) -> str:
        """Returns a two-line text representation of the tape with a '^' pointer under the head."""
        display = str(self)
        size = len(display)

        display += "\n"

        all_indeces = list(self.__cells.keys()) + [self.__head_pos]
        min_index = min(all_indeces)
        relative_pos = self.__head_pos - min_index

        for i in range(size):
            if i != relative_pos:
                display += " "
            else:
                display += "^"

        return display
    