def RectangleArea(Length, Width):
    Result = 0
    Result = Length * Width
    return Result


def main():
    Length = float(input("Enter length : "))
    Width = float(input("Enter width : "))

    Ans = RectangleArea(Length, Width)
    print("Area of rectangle is : ", Ans)


if __name__ == "__main__":
    main()