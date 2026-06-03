import pytest
import builtins
from src.parser import TransitionParser


def test_parser_valid_file(tmp_path):
    # Test parsing a valid file using a real temporary file provided by pytest
    file_path = tmp_path / "valid.txt"
    file_path.write_text("init 0 1 R state1\n\ninit 1 0 L state2\n  \n", encoding="utf-8")
    
    parser = TransitionParser(str(file_path))
    table = parser.create_trasition_table()
        
    rules_0 = table.get_rules("init", "0")
    rules_1 = table.get_rules("init", "1")
    
    assert len(rules_0) == 1
    assert rules_0[0].new_symbol == "1"
    assert rules_0[0].direction == "R"
    
    assert len(rules_1) == 1
    assert rules_1[0].new_symbol == "0"
    assert rules_1[0].direction == "L"


def test_parser_invalid_arguments(tmp_path):
    # Test if ValueError is raised when a line has an incorrect number of arguments
    file_path = tmp_path / "invalid.txt"
    file_path.write_text("init 0 1 R\n", encoding="utf-8")
    
    parser = TransitionParser(str(file_path))
    
    with pytest.raises(ValueError, match="Invalid number of arguments in line"):
        parser.create_trasition_table()


def test_parser_file_not_found(tmp_path):
    # Test FileNotFoundError using a path that does not exist in the temporary directory
    missing_file = tmp_path / "nonexistent.txt"
    parser = TransitionParser(str(missing_file))
    
    with pytest.raises(FileNotFoundError, match="was not found"):
        parser.create_trasition_table()


def test_parser_is_a_directory(tmp_path):
    # Test IsADirectoryError by passing the temporary directory itself instead of a file
    parser = TransitionParser(str(tmp_path))
    
    with pytest.raises(IsADirectoryError, match="is a dir, not a file"):
        parser.create_trasition_table()


def test_parser_permission_error(mocker):
    # Test PermissionError using a targeted mock that only blocks our specific file
    original_open = builtins.open
    
    def safe_mock_open(filename, *args, **kwargs):
        if filename == "protected.txt":
            raise PermissionError("Access denied")
        return original_open(filename, *args, **kwargs)
        
    mocker.patch("builtins.open", side_effect=safe_mock_open)
    parser = TransitionParser("protected.txt")
    
    with pytest.raises(PermissionError, match="You do not have rights to open this file"):
        parser.create_trasition_table()


def test_parser_unexpected_error(mocker):
    # Test RuntimeError using a targeted mock to simulate a hardware/OS level failure
    original_open = builtins.open
    
    def safe_mock_open(filename, *args, **kwargs):
        if filename == "dummy.txt":
            raise IOError("Disk failure")
        return original_open(filename, *args, **kwargs)
        
    mocker.patch("builtins.open", side_effect=safe_mock_open)
    parser = TransitionParser("dummy.txt")
    
    with pytest.raises(RuntimeError, match="Unexpected error: Disk failure"):
        parser.create_trasition_table()