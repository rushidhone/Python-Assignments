def Arithmetic(No1, No2):
    print("Addition is : ", No1 + No2)
    print("Subtraction is : ", No1 - No2)
    print("Multiplication is : ", No1 * No2)

    if No2 != 0:
        print("Division is : ", No1 / No2)
    else:
        print("Division by zero is not allowed")


def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Arithmetic(Value1, Value2)


if __name__ == "__main__":
    main()