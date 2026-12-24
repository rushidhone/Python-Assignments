def Square(No):
    Result = 0
    Result = No * No
    return Result


def main():
    Value = int(input("Enter a number : "))

    Ans = Square(Value)
    print("Square is : ", Ans)


if __name__ == "__main__":
    main()