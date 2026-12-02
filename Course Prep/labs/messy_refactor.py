"""Day 6: refactor this working script without changing its printed output."""
import json

SAMPLE_RECORDS: list[dict[str, str]] = [
    {"id": "a", "text": "  Hello   AI  ", "source": "notes"},
    {"id": "b", "text": "Hello AI", "source": "notes"},
    {"id": "c", "text": "   ", "source": "notes"},
    {"id": "d", "text": "Useful data", "source": "web"},
]


def is_valid_record(record: object) -> bool:
    """Return True if record is a dict with non-empty string id, text, and source."""
    if not isinstance(record, dict):
        return False
    required_fields = ("id", "text", "source")
    return all(
        isinstance(record.get(field), str) and bool(record[field].strip())
        for field in required_fields
    )


def clean_text(text: str) -> str:
    """Collapse internal whitespace and strip leading/trailing whitespace."""
    return " ".join(text.split())


def dedupe_stable(records: list[object]) -> list[dict[str, str]]:
    """Keep the first valid record for each unique cleaned text without mutating input."""
    seen: set[str] = set()
    unique_records: list[dict[str, str]] = []

    for record in records:
        if not is_valid_record(record):
            continue

        cleaned = clean_text(record["text"])
        if cleaned in seen:
            continue

        seen.add(cleaned)
        updated_record = dict(record)
        updated_record["text"] = cleaned
        unique_records.append(updated_record)

    return unique_records


def run_pipeline(records: list[object] | None = None) -> list[dict[str, str]]:
    """Run validation, cleaning, and stable deduplication on the given records."""
    source_records = SAMPLE_RECORDS if records is None else records
    return dedupe_stable(source_records)


if __name__ == "__main__":
    result = run_pipeline()
    print(json.dumps(result, ensure_ascii=False))
