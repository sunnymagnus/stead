from encodings import utf_8

def create_file():
    with open("data.txt","w",encoding="utf_8") as file :
        file.write("This is a python file example")
        file.write("\n\nline number 2")

def write_into_file(lines : list[object]):
    with open("data.txt","a",encoding="utf_8") as file :
        file.writelines(lines)

def main():
    lines=["\n\nwelcome\t","\tto","\tFiles"]
    create_file()
    write_into_file(lines)

if __name__ == "__main__" :
    main()