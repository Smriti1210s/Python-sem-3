
text = input("Enter a string or number: ")

if text == text[::-1]:
    print(text, "is a palindrome")
else:
    print(text, "is not a palindrome")
