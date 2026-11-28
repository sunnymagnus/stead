from core import is_valid_record, normalize_text, summarize_records


# 1. Try normalize_text with strings you can see directly.
text_one = "  Hello   AI  "
text_two = "Hello\nworld\t!"
text_three = " \t\n "

print(normalize_text(text_one))      # Hello AI
print(normalize_text(text_two))      # Hello world !
print(normalize_text(text_three))    # Prints an empty line


# 2. Try is_valid_record with manual dictionaries.
good_record = {
    "id": "a",
    "text": "Hello AI",
    "source": "notes",
}

bad_record = {
    "id": "b",
    "text": "   ",
    "source": "notes",
}

print(is_valid_record(good_record))  # True
print(is_valid_record(bad_record))   # False


# 3. Put records into a list and count them.
records = [
    good_record,
    bad_record,
    {
        "id": "c",
        "text": "Useful text",
        "source": "sample",
    },
]

print(summarize_records(records))
# {'total': 3, 'valid': 2, 'invalid': 1}
