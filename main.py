def print_card():
    width = 41
    lines = [
        "*",
        "/*\\",
        "/***\\",
        "/*****\\",
        "/*******\\",
        "/*********\\",
        "|||",
        "",
        "WSZYSTKIEGO NAJLEPSZEGO!",
        "Wesołych Świąt",
    ]

    print("*" * width)
    print("*" + " " * (width - 2) + "*")
    for line in lines:
        print("*" + line.center(width - 2) + "*")
    print("*" + " " * (width - 2) + "*")
    print("*" * width)


if __name__ == '__main__':
    print_card()