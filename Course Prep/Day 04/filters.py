from collections.abc import Callable
from core import is_valid_record


def make_source_filter(text : str)  -> Callable[[object],bool]:
    """Create a predicate that keeps valid records from one exact source.

    Args:
        source: Source name to match exactly (case-sensitive, not trimmed).

    Returns:
        A function that takes any object and returns True only if it is a
        valid record whose source equals `source`.

    Raises:
        TypeError: If source is not a str.
        ValueError: If source is empty or whitespace-only.
    """
    if not isinstance(text,str) :
        raise TypeError(f"expected string but got {type(text).__name__}")
    
    if not text.strip() :
        raise ValueError(" String must not be empty ")

    def source_checker(record : object ) -> bool :
        return is_valid_record(record) and record["source"] == text 
    
    return source_checker
        
def filter_records(records : list[object] , predicate : Callable[[object],bool]) -> list[object]:
    """
    filters the records with correct source name 

    args :
        
        a list of records and a predicate ( keep_notes = make_source_filter(notes) )
    
    returns :

        a list of the records with valid source name 
    """
    return list(filter(predicate,records))

def matches_source( record : object , text : str) -> bool :
    """
    checks if a record is valid or not and source name matches or not

    args :
        a record and text to validate the source 
    
    returns :
        true if the record is valid and the source name matches with given source 
        false is not 
    """
    return is_valid_record(record) and record["source"] == text 



