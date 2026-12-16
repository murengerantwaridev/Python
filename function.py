def main():
    name = input("what's your name? ")
    hello(name)


def hello(name="world"):
    print(f"Hello {name}")


main()
