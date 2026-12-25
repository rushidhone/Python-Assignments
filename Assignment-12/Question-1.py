def CheckVowel(Char):
    if Char.lower() in "aeiou":
        print("Vowel")
    elif Char.isalpha():
        print("Consonant")
    else:
        print("Invalid character")


def main():
    Value = input("Enter a character : ")

    if len(Value) == 1:
        CheckVowel(Value)
    else:
        print("Enter only one character")


if __name__ == "__main__":
    main()