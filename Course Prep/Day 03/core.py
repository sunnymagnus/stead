def normalise_text( text : str , * , Lowercase : bool = False , min_chars : int = 3 ) -> str :
    if not isinstance(text,str):
        raise TypeError(f"input must be string but got {type(text).__name__}")
    if not isinstance(Lowercase,bool) :
        raise TypeError(f"input must be True or false but got {type(Lowercase).__name__}")
    if not isinstance(min_chars,int)  :
        raise TypeError(f"input must be int but got {type(min_chars).__name__}")
    if min_chars < 0:
        raise ValueError("min_chars must be >= 0")

        
    cleaned=" ".join(text.split())

    if Lowercase:
        cleaned = cleaned.lower()
    if not has_min_length(cleaned, min_chars):
        raise ValueError("Text is shorter than minimum characters")

    return cleaned
    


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

def has_min_length(cleaned_text : str , value : int ) -> bool :
    if not isinstance(value, int) or isinstance(value, bool) :
        raise TypeError(f"input must be int but got {type(value).__name__}")
    if len(cleaned_text)>=value :
        return True
    else : return False

def deduplicate_records(records: list[dict]) -> list[dict]:
    if not isinstance(records, list):
        raise TypeError("records must be a list")

    seen: set[str] = set()
    unique_records: list[dict] = []

    for record in records:
        if not isinstance(record, dict):
            raise TypeError(f"each record must be a dict, got {type(record).__name__}")

        cleaned_text = normalise_text(record["text"], Lowercase=False,min_chars=0)

        if cleaned_text in seen:
            continue

        seen.add(cleaned_text)
        new_record = record.copy()
        new_record["text"] = cleaned_text
        unique_records.append(new_record)
        print(seen)

    return unique_records

print(deduplicate_records([
    {"id": 1, "source": "a", "text": "Hello  world"},
    {"id": 2, "source": "b", "text": "hello world"},
    {"id": 3, "source": "c", "text": "Hello world "},
]))