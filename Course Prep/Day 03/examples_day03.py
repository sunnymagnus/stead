import copy
from core import deduplicate_records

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
], "Example 1 failed: order or first-seen IDs are wrong"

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