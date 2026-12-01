import copy

from filters import filter_records, make_source_filter, matches_source


def expect_error(error_type: type[Exception], func, *args) -> None:
    """Assert that func(*args) raises exactly error_type."""
    try:
        func(*args)
    except error_type:
        return
    raise AssertionError(f"{func.__name__}{args} should raise {error_type.__name__}")


def test_make_source_filter() -> None:
    r1 = {"id": "a", "text": "AI", "source": "notes"}
    r2 = {"id": "b", "text": "AI", "source": "Notes"}
    r3 = {"id": "c", "text": "ML", "source": "web"}

    keep_notes = make_source_filter("notes")
    keep_web = make_source_filter("web")

    # --- File 3 examples 1-3 ---
    assert keep_notes(r1) is True            # Example 1: exact match
    assert keep_notes(r2) is False           # Example 2: case-sensitive
    assert keep_notes(None) is False         # Example 3: malformed, no crash

    # --- Independence of closures ---
    assert keep_notes(r3) is False
    assert keep_web(r3) is True
    assert keep_web(r1) is False
    assert keep_notes is not keep_web

    # --- Malformed records return False (never raise) ---
    for bad in [None, {}, {"id": "d"}, "notes", 123, [], {"source": "notes"}]:
        assert keep_notes(bad) is False, f"{bad!r} should give False"

    # --- Source is stored exactly, not trimmed ---
    assert make_source_filter(" notes")(r1) is False
    assert make_source_filter("notes ")(r1) is False

    # --- Invalid configuration ---
    expect_error(TypeError, make_source_filter, 123)
    expect_error(TypeError, make_source_filter, None)
    expect_error(ValueError, make_source_filter, "")
    expect_error(ValueError, make_source_filter, "   ")


def test_filter_records() -> None:
    r1 = {"id": "a", "text": "AI", "source": "notes"}
    r2 = {"id": "b", "text": "AI", "source": "Notes"}
    r3 = {"id": "c", "text": "ML", "source": "web"}
    records = [r1, r2, r3]

    keep_notes = make_source_filter("notes")
    keep_web = make_source_filter("web")

    # --- filter_records ---
    snapshot = copy.deepcopy(records)
    result = filter_records(records, keep_notes)

    assert result == [r1]
    assert result[0] is r1                   # original object, not a copy
    assert result is not records             # new list
    assert records == snapshot               # input list and dicts unchanged
    assert filter_records(records, keep_web) == [r3]
    assert filter_records([], keep_notes) == []
    assert filter_records(records, make_source_filter("nothing")) == []

    # order is preserved
    r4 = {"id": "e", "text": "DL", "source": "notes"}
    assert filter_records([r4, r2, r1], keep_notes) == [r4, r1]


def test_matches_source() -> None:
    r1 = {"id": "a", "text": "AI", "source": "notes"}
    r2 = {"id": "b", "text": "AI", "source": "Notes"}
    r3 = {"id": "c", "text": "ML", "source": "web"}

    keep_notes = make_source_filter("notes")

    # --- matches_source ---
    assert matches_source(r1, "notes") is True
    assert matches_source(r2, "notes") is False
    assert matches_source(None, "notes") is False
    assert matches_source({"id": "d"}, "notes") is False

    # --- both styles agree on every input, including bad ones ---
    for rec in [r1, r2, r3, None, {}, {"id": "d"}, "x"]:
        assert keep_notes(rec) == matches_source(rec, "notes")

