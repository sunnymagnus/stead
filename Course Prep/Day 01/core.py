def normalise_text(text : str) -> str :
    if not isinstance(text,str):
        raise TypeError("expected string type")
    clean_text=text.strip().expandtabs(1).replace("\n"," ")
    return clean_text


def is_valid_record(text : dict) -> list[bool]:
    if not isinstance(text, dict):
        return False
    required_fields = ("id", "text", "source")
    
    return all(
        isinstance(text.get(field), str) and text[field].strip()
        for field in required_fields
    )    

def summarize_records(records: list[object]) -> dict[str, int]:
    """Count total, valid and invalid records without changing the input list."""
    if not isinstance(records, list):
        raise TypeError("records must be a list")

    valid = sum(is_valid_record(record) for record in records)
    return {
        "total": len(records),
        "valid": valid,
        "invalid": len(records) - valid,
    }



# pyrefly: ignore[parse-error]
def main():
    print(normalise_text("Hello\nworld\t!"))
    print(summarize_records([
    {
      "id": "a",
      "text": "Hello AI",
      "source": "notes"
    },
    {
      "id": "b",
      "text": "   ",
      "source": "notes"
    },
    {
      "id": "c",
      "text": "Useful text",
      "source": "sample"
    }
  ]))

if __name__ == "__main__":
    main()