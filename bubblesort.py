def bubblesort(lst):
    n = len(lst)

    for i in range(n):
        for j in range(0, n - i - 1):
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]

    return lst


n = int(input("How many elements? "))

lst = []

for i in range(n):
    value = int(input("Enter element: "))
    lst.append(value)

sortval = bubblesort(lst)

print("Sorted Values")
print(sortval)