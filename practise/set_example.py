def rem_duplicates( text : list[str] ,cleaned_words : list = [] ) -> tuple[list[str],set] :
    """
    args :
        list of str 
        list cleaned_words is created when rem_duplicates is called 
    
    working :
        removes all the whitespaces in between each item in text : list[str]
        and adds them to seen and cleaned_words
        
    return :
        returns a set and list of cleaned words
    """
    seen : set = set()
    for item in text :
        cleaned=" ".join(item.split())
        
        seen.add(cleaned)
        cleaned_words.append(cleaned)

    return cleaned_words,seen

def main() -> None :

    words,rem_duplicate=rem_duplicates(["  helllow \t ","helllow","  world  ","print"])
    print(words)
    print(rem_duplicate)


if __name__ == "__main__":
    main()