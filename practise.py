def normalize_text(text: str) -> str:
    """Return text with leading/trailing and repeated whitespace removed.

    The function keeps case, punctuation and Unicode characters unchanged.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return " ".join(text.split())