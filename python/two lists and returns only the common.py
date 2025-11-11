
list1 = input("Enter elements of first list separated by spaces: ").split()
list2 = input("Enter elements of second list separated by spaces: ").split()


common = list(set(list1) & set(list2))

print("Common elements are:", common)
