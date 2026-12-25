def CheckPerfect(No):
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    if No > 0 and Sum == No:
        return True
    else:
        return False


def main():
    Value = int(input("Enter a number : "))

    Ans = CheckPerfect(Value)

    if Ans:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")


if __name__ == "__main__":
    main()