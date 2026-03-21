formatters = [
    "plain",
    "bold",
    "italic",
    "header",
    "link",
    "inline-code",
    "ordered-list",
    "unordered-list",
    "new-line"
]

special_commands = ["!help", "!done"]

markdown = ""

while True:
    command = input("Choose a formatter: ")

    # ---------- HELP ----------
    if command == "!help":
        print("Available formatters: plain bold italic header link inline-code ordered-list unordered-list new-line")
        print("Special commands: !help !done")

    # ---------- DONE ----------
    elif command == "!done":
        # збереження у файл
        with open("output.md", "w", encoding="utf-8") as file:
            file.write(markdown)
        break

    # ---------- PLAIN ----------
    elif command == "plain":
        text = input("Text: ")
        markdown += text + "\n"
        print(markdown)

    # ---------- BOLD ----------
    elif command == "bold":
        text = input("Text: ")
        markdown += f"**{text}**\n"
        print(markdown)

    # ---------- ITALIC ----------
    elif command == "italic":
        text = input("Text: ")
        markdown += f"*{text}*\n"
        print(markdown)

    # ---------- INLINE CODE ----------
    elif command == "inline-code":
        text = input("Text: ")
        markdown += f"`{text}`\n"
        print(markdown)

    # ---------- HEADER ----------
    elif command == "header":
        while True:
            level = int(input("Level: "))
            if 1 <= level <= 6:
                break
            else:
                print("The level should be within the range of 1 to 6")

        text = input("Text: ")
        markdown += "#" * level + " " + text + "\n"
        print(markdown)

    # ---------- LINK ----------
    elif command == "link":
        label = input("Label: ")
        url = input("URL: ")
        markdown += f"[{label}]({url})\n"
        print(markdown)

    # ---------- NEW LINE ----------
    elif command == "new-line":
        markdown += "\n"
        print(markdown)

    # ---------- ORDERED LIST ----------
    elif command == "ordered-list":
        while True:
            rows = int(input("Number of rows: "))
            if rows > 0:
                break
            else:
                print("The number of rows should be greater than zero")

        for i in range(1, rows + 1):
            row_text = input(f"Row #{i}: ")
            markdown += f"{i}. {row_text}\n"

        print(markdown)

    # ---------- UNORDERED LIST ----------
    elif command == "unordered-list":
        while True:
            rows = int(input("Number of rows: "))
            if rows > 0:
                break
            else:
                print("The number of rows should be greater than zero")

        for i in range(1, rows + 1):
            row_text = input(f"Row #{i}: ")
            markdown += f"* {row_text}\n"

        print(markdown)

    # ---------- UNKNOWN ----------
    else:
        print("Unknown formatting type or command")