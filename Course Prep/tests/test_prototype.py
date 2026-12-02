import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from labs.messy_refactor import SAMPLE_RECORDS, run_pipeline

BASELINE_JSON = '[{"id": "a", "text": "Hello AI", "source": "notes"}, {"id": "d", "text": "Useful data", "source": "web"}]'


def test_prototype_matches_baseline() -> None:
    actual = run_pipeline(SAMPLE_RECORDS)
    expected = json.loads(BASELINE_JSON)
    assert actual == expected
