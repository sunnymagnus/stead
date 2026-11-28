"""
Q10. Write build_batch
(items: list[str], *, batch: list[str] | None = None, min_chars: int = 3) -> list[str] that:

adds each item to batch only if its cleaned length is >= min_chars
never leaks state between calls
raises TypeError if items isn't a list
raises ValueError if min_chars < 0

"""


def build_batch(items: list[str], *, batch: list[str] | None = None, min_chars: int = 3) -> list[str] :
    
    """
    adds each item to batch only if its cleaned length is >= min_chars
    never leaks state between calls
    raises TypeError if items isn't a list
    raises ValueError if min_chars < 0

    """

    if not isinstance(items, list):
        raise TypeError(f"items is expected to be else but got {type(items).__name__}")

    if batch is None :
        batch = []
    if min_chars<0:
            raise ValueError("not an expected value")
    
    for x in items :

        cleaned=" ".join(x.split())

        
        if len(cleaned) >= min_chars:
            batch.append(cleaned)
    
    return batch

def main() :
    
    raw=input("enter the input : ")
    text=raw.split(",")
    print(build_batch(text))


if __name__ == "__main__":
    main()

