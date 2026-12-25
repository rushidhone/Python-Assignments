def SumDigits(No):
    Result = 0
    No = abs(No)

    while No > 0:
        Digit = No % 10
        Result = Result + Digit
        No = No // 10

    return Result


def main():
    Value = int(input("Enter a number : "))

    Ans = SumDigits(Value)
    print("Sum of digits is : ", Ans)


if __name__ == "__main__":
    main()