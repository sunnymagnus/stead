
import copy
import pytest
from core import normalise_text, has_min_length, deduplicate_records, is_valid_record, summarize_records

def test_normalise_text():
    assert normalise_text("  AI Lab ", Lowercase=True) == "ai lab", "Example 1 failed"

def test_has_min_lenght():
    assert has_min_length("  AI  ", 2) is True, "Example 2 failed"
    assert has_min_length("AI", 3) is False, "Example 3 failed"


def test_deduplicate_records():
    """
     all assertions already written is used in testing file

    """
    records1 = [
    {"id": 1, "text": "  Hello AI "},
    {"id": 2, "text": "Hello   AI"},
    {"id": 3, "text": "Data"},
    ]
    original_record1 = copy.deepcopy(records1)

    output_1 = deduplicate_records(records1)
    assert output_1 == [
    {"id": 1, "text": "Hello AI"},
    {"id": 3, "text": "Data"},
    ]   , "Example 1 failed: order or first-seen IDs are wrong"

    # Original must be unchanged after the call
    assert records1 == original_record1, "Original list or dicts were mutated"

    # Aliasing check: mutating output[0]["text"] must NOT affect original
    output_1[0]["text"] = "CHANGED"
    assert records1[0]["text"] == "  Hello AI ", "Aliasing bug: changing output mutated original"

    # Example 2: Case-sensitive ("AI" and "ai" are both retained)
    records2 = [
        {"id": 1, "text": "AI"},
        {"id": 2, "text": "ai"},
    ]
    output2 = deduplicate_records(records2)
    assert output2 == [
    {"id": 1, "text": "AI"},
    {"id": 2, "text": "ai"},
    ], "Example 2 failed: both 'AI' and 'ai' should be retained"


    assert deduplicate_records([]) == [], "Example 3 failed: expected []"

    print("All Day 03 examples passed!")


def test_is_valid_record():
    assert is_valid_record({"id": "1", "text": "AI", "source": "notes"}) is True

    
    assert is_valid_record({"id": "1", "text": "AI"}) is False
    assert is_valid_record({"id": "1", "text": "   ", "source": "notes"}) is False
    assert is_valid_record({"id": 1, "text": "AI", "source": "notes"}) is False
    assert is_valid_record(None) is False
    assert is_valid_record("not a dict") is False


def test_summarize_records():
    records = [
        {"id": "1", "text": "AI", "source": "notes"},
        {"id": "2", "text": "   ", "source": "web"},
        {"id": "3", "text": "ML"},
        "invalid",
    ]
    snapshot = copy.deepcopy(records)

    assert summarize_records(records) == {"total": 4, "valid": 1, "invalid": 3}
    assert records == snapshot  # input list and dicts unchanged

    assert summarize_records([]) == {"total": 0, "valid": 0, "invalid": 0}

    with pytest.raises(TypeError):
        summarize_records("not a list")