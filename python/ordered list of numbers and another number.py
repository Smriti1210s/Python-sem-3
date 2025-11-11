
def check_number(num_list, n):
    if n in num_list:
        return True
    else:
        return False

num_list = list(map(int, input("Enter numbers in order separated by spaces: ").split()))
n = int(input("Enter number to search: "))

result = check_number(num_list, n)
print("Is the number present in the list?", result)
