
def collect_words(text: str,*, words: list[str] | None = None  ) -> list[str]:
    """
    This function should return a fresh 
    list of cleaned words each call. Find the bug and fix it using the None pattern.
    """

    if words is None :
        words = []

    for w in text.split():
        words.append(w.lower())
    return words

def main():

    print(collect_words("hellow world"))

if __name__ == "__main__" :
    main()