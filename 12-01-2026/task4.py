with open("document.bin", "rb") as inp:
    byte_data = inp.read(4)
    print(byte_data.decode("utf-8"))
