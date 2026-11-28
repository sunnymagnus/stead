def has_min_length(cleaned_text : str , value : int ) -> bool :
    if not isinstance(value, int) or isinstance(value, bool) :
        raise TypeError(f"input must be int but got {type(value).__name__}")
    if len(cleaned_text)>=value :
        return True
    else : return False

    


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
    

def main() -> None :
    raw = input ("enter text to clean and minimum characters length(not AI tokens) : ")
    print(normalise_text(raw))

if __name__ == "__main__" :
    main()
