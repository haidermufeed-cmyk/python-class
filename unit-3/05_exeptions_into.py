def parse(text):
    return int(text)

def load_reading(text):
    return parse(text)*2

def main():
    for text in ["21", "x", "5"]:
        try:
            print(text, "->", load_reading(text))
        except ValueError:
            print(text, "is not a number")
main()
