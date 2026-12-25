def CheckPalindrome(No):
    Original = No
    Result = 0

    while No > 0:
        Digit = No % 10
        Result = Result * 10 + Digit
        No = No // 10

    if Original == Result:
        return True
    else:
        return False


def main():
    Value = int(input("Enter a number : "))

    Ans = CheckPalindrome(Value)

    if Ans:
        print("Palindrome")
    else:
        print("Not a Palindrome")


if __name__ == "__main__":
    main()