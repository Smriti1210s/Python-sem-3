ch = input("Enter a single letter: ").lower()

if len(ch) == 1:
    if ch in ('a', 'e', 'i', 'o', 'u'):
        print(ch, "is a vowel.")
    else:
        print(ch, "is not a vowel.")
else:
    print("Please enter only one character.")
