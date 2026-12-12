# Exception Handling in Python: Avoiding Index Errors
list1 = [10, 20, 30, 40]

try:
    print(list1[5])
except IndexError:
    print("You're out of list range")
