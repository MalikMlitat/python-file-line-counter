import pytest
from file_counter import file_counter

def test_file_counter_valid_file():
    assert 5 == file_counter.count_lines("testdata/file_with_5_lines.txt")
def test_empty_file_returns_zero():
    assert 0 == file_counter.count_lines("testdata/file_with_0_lines.txt")


def test_single_line_with_trailing_newline():
    assert 1 == file_counter.count_lines("testdata/file_with_1_line.txt")


def test_single_line_without_trailing_newline():
    assert 1 == file_counter.count_lines("testdata/file_with_1_line_no_newline.txt")


def test_last_line_without_trailing_newline():
    assert 3 == file_counter.count_lines("testdata/file_with_3_lines_no_trailing_newline.txt")


def test_large_file():
    assert 10_000 == file_counter.count_lines("testdata/file_with_10000_lines.txt")



def test_empty_lines_are_counted():
    assert 3 == file_counter.count_lines("testdata/file_with_empty_line.txt")


def test_file_with_only_empty_lines():
    assert 3 == file_counter.count_lines("testdata/file_with_only_empty_lines.txt")


def test_whitespace_only_lines_are_counted():
    assert 4 == file_counter.count_lines("testdata/file_with_whitespace_lines.txt")


def test_single_character_line_is_counted():
    assert 1 == file_counter.count_lines("testdata/file_with_single_char_line.txt")


def test_mixed_short_and_long_lines():
    assert 4 == file_counter.count_lines("testdata/file_with_short_and_long_lines.txt")



def test_windows_line_endings():
    assert 3 == file_counter.count_lines("testdata/file_with_windows_line_endings.txt")


def test_arabic_text():
    assert 2 == file_counter.count_lines("testdata/file_with_arabic_text.txt")



def test_non_existing_file_raises_error():
    with pytest.raises(FileNotFoundError):
        file_counter.count_lines("testdata/does_not_exist.txt")

