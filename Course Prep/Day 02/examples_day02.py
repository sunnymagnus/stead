
from core import normalise_text, has_min_length

# Example 1
assert normalise_text("  AI Lab ", Lowercase=True) == "ai lab", "Example 1 failed"

# Example 2
assert has_min_length("  AI  ", 2) is True, "Example 2 failed"

# Example 3
assert has_min_length("AI", 3) is False, "Example 3 failed"

# Example 4
try:
    has_min_length("AI", True)
    assert False, "Example 4 failed: TypeError was not raised"
except TypeError:
    pass

print("All 4 examples passed!")
