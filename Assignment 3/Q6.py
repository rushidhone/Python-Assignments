import sys

def DisplayDetails(Value):
    print("Data type is : ", type(Value))
    print("Memory address is : ", id(Value))
    print("Size in bytes is : ", sys.getsizeof(Value))


def main():
    Value = input("Enter a value : ")

    DisplayDetails(Value)


if __name__ == "__main__":
    main()