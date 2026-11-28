def greet(name : str , greeting : str = "Hellow Mr ") -> str :
    return f"{greeting},{name}"


def main():
    text=input("Enter your name :")
    print(greet(text))

if __name__ == "__main__" :
    main()   