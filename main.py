def showOptions() -> None:
    print("Options:\n1 - Insert line\n2 - Save lines\n0 - Exit")
    return None


def askChoice() -> int:
    try:
        choice = int(input("Your choice: "))
    except ValueError:
        return -1
    return choice


def saveLines(lines: list[str]) -> None:
    filename = input("Insert filename: ")
    try:
        with open(filename, "w", encoding="UTF-8") as filehandle:
            for line in lines:
                filehandle.write(line + "\n")
    except OSError:
        print("Couldn't write file '{}'".format(filename))
    return None


def insertLine(lines: list[str]) -> None:
    line = input("Insert text: ")
    lines.append(line)
    return None


def main() -> None:
    print("Program starting.")
    lines: list[str] = []

    try:
        while True:
            showOptions()
            choice = askChoice()

            if choice == 1:
                insertLine(lines)
            elif choice == 2:
                saveLines(lines)
                break
            elif choice == 0:
                break
            else:
                print("Unknown option!")

            print()

    except KeyboardInterrupt:
        if len(lines) == 0:
            print("Closing suddenly.")
        else:
            print("Keyboard interrupt and unsaved progress!")
            y_n = input("Save before quit(y/n)?: ")

            if y_n.lower() == "y":
                saveLines(lines)

    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
