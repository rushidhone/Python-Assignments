def ReverseNumber(No):
    Result = 0
    Sign = -1 if No < 0 else 1
    No = abs(No)

    while No > 0:
        Digit = No % 10
        Result = Result * 10 + Digit
        No = No // 10

    return Result * Sign


def main():
    Value = int(input("Enter a number : "))

    Ans = ReverseNumber(Value)
    print("Reverse number is : ", Ans)


if __name__ == "__main__":
    main()