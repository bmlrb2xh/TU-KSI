with open("text.txt", "r") as inp:
    text = inp.read().split("\n")
    for line in text:
        print(line)
