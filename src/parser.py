from src.transition import TransitionRule, TransitionTable

class TransitionParser:
    """A parser responsible for reading and validating transition rules from a text file."""

    def __init__(self, filename: str):
        """Initializes the parser with the path to the transition rules file."""
        self.__filename = filename

    def create_trasition_table(self) -> TransitionTable:
        """Parses the file line by line and returns a fully populated TransitionTable.

        Raises:
            ValueError: If a line does not contain exactly 5 arguments.
            FileNotFoundError: If the specified file does not exist.
            IsADirectoryError: If the provided path points to a directory.
            PermissionError: If there are insufficient permissions to access the file.
            RuntimeError: If an unexpected error occurs during file operations.
        """
        try:
            with open(self.__filename, "r", encoding="utf-8") as file_handler:
                table = TransitionTable()
                for line in file_handler:
                    line = line.strip()    # delete whitespaces at the begining and ending of the line
                    if not line:
                        continue

                    args = line.split()     # take args from the line
                    if len(args) != 5:      # we need 5 args to create a rule
                        raise ValueError(f"Invalid number of arguments in line: {line}")
                    
                    # add new rule to the rules' table
                    new_rule = TransitionRule(args[0], args[1], args[2], args[3], args[4])
                    table.add_rule(rule=new_rule)
                
                return table

        except FileNotFoundError:
            raise FileNotFoundError(f"File {self.__filename} was not found")
        except IsADirectoryError:
            raise IsADirectoryError(f"{self.__filename} is a dir, not a file")
        except PermissionError:
            raise PermissionError("You do not have rights to open this file")
        except ValueError:
            raise 
        except Exception as e:
            raise RuntimeError(f"Unexpected error: {e}")
    