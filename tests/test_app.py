import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.app import dedupe_header

def test_unique_columns():
    assert dedupe_header(["id", "name", "age"]) == ["id", "name", "age"]

def test_duplicate_columns():
    assert dedupe_header(["id", "id", "id"]) == ["id", "id.1", "id.2"]

def test_mixed_columns():
    cols = ["id", "name", "id", "name", "name"]
    expected = ["id", "name", "id.1", "name.1", "name.2"]
    assert dedupe_header(cols) == expected

def test_empty_list():
    assert dedupe_header([]) == []

def test_single_element():
    assert dedupe_header(["column"]) == ["column"]

def test_multiple_duplicates():
    assert dedupe_header(["a", "a", "a", "b", "b", "c"]) == ["a", "a.1", "a.2", "b", "b.1", "c"]

def test_special_characters():
    assert dedupe_header(["col-1", "col-1", "col_2"]) == ["col-1", "col-1.1", "col_2"]

def test_add_numbers():
    from app.app import add_numbers
    assert add_numbers(2, 3) == 5
    assert add_numbers(-1, 1) == 0
    assert add_numbers(0, 0) == 0