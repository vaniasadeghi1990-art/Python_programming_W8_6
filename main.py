import svgwrite
from svgwrite import Drawing
from drawLib import drawSquare, drawCircle, saveSvg


def askChoice() -> int:
    try:
        return int(input("Your choice: "))
    except ValueError:
        return -1


def askNumber(PPrompt: str) -> float:
    while True:
        try:
            return float(input(PPrompt))
        except ValueError:
            print("Invalid number, try again.")


def showOptions() -> None:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Save svg")
    print("0 - Exit")
    return None


def askSquare(PDwg: Drawing) -> None:
    print("Insert square")
    Left = askNumber("- Left edge position: ")
    Top = askNumber("- Top edge position: ")
    Side = askNumber("- Side length: ")
    Fill = input("- Fill color: ")
    Stroke = input("- Stroke color: ")
    drawSquare(PDwg, Left, Top, Side, Fill, Stroke)
    return None


def askCircle(PDwg: Drawing) -> None:
    print("Insert circle")
    CenterX = askNumber("- Center X position: ")
    CenterY = askNumber("- Center Y position: ")
    Radius = askNumber("- Radius: ")
    Fill = input("- Fill color: ")
    Stroke = input("- Stroke color: ")
    drawCircle(PDwg, CenterX, CenterY, Radius, Fill, Stroke)
    return None


def askSave(PDwg: Drawing) -> None:
    Filename = input("Insert filename: ")
    print(f'Saving file to "{Filename}"')
    Answer = input("Proceed (y/n)?: ").strip().lower()
    if Answer == "y":
        saveSvg(PDwg, Filename)
        print("Vector saved successfully!")
    else:
        print("Saving cancelled.")
    return None


def main() -> None:
    print("Program starting.")
    Dwg = svgwrite.Drawing()
    while True:
        showOptions()
        Choice = askChoice()
        if Choice == 1:
            askSquare(Dwg)
        elif Choice == 2:
            askCircle(Dwg)
        elif Choice == 3:
            askSave(Dwg)
        elif Choice == 0:
            print("Exiting program.")
            break
        else:
            print("Unknown choice.")
        print()
    print()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
