def Factorial(No):
    Result = 1

    for i in range(1, No + 1):
        Result = Result * i

    return Result


def main():
    Value = int(input("Enter a number : "))

    if Value < 0:
        print("Enter a non-negative number")
    else:
        Ans = Factorial(Value)
        print("Factorial is : ", Ans)


if __name__ == "__main__":
    main()