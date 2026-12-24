def OddNumbers(No):
    for i in range(1, No + 1, 2):
        print(i, end=" ")


def main():
    Value = int(input("Enter a number : "))

    OddNumbers(Value)


if __name__ == "__main__":
    main()