def CountDigits(No):
    Count = 0
    No = abs(No)

    if No == 0:
        return 1

    while No > 0:
        Count = Count + 1
        No = No // 10

    return Count


def main():
    Value = int(input("Enter a number : "))

    Ans = CountDigits(Value)
    print("Count of digits is : ", Ans)


if __name__ == "__main__":
    main()