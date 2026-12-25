def CheckGrade(Marks):
    if Marks >= 75:
        return "Distinction"
    elif Marks >= 60:
        return "First Class"
    elif Marks >= 50:
        return "Second Class"
    else:
        return "Fail"


def main():
    Marks = int(input("Enter marks : "))

    if Marks < 0 or Marks > 100:
        print("Invalid marks")
    else:
        Ans = CheckGrade(Marks)
        print("Grade is : ", Ans)


if __name__ == "__main__":
    main()