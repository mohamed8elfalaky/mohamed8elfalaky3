def mo(search, low, high, arry):
    while low <= high:
        mid = (low + high) // 2

        if arry[mid] == search:
            return mid
        elif arry[mid] < search:
            low = mid + 1
        else:
            high = mid - 1

    return -1

file1 = open(r"C:\Users\User\OneDrive\Desktop\file1.txt.txt", "r")
file2 = open(r"C:\Users\User\OneDrive\Desktop\file2.txt.txt", "r")

file1_lines = file1.readlines()
file2_lines = file2.readlines()
lines = file1_lines + file2_lines

lines.sort()
search = input("enter the word to search: ")
result = mo(search, 0, len(lines)-1, lines)
if search.lower() in [line.lower() for line in file1_lines]:
    print("Word found in file1.txt")
elif search.lower() in [line.lower() for line in file2_lines]:
    print("Word found in file2.txt")
else:
    print("Word not found in either file.")

for i in lines:
    i = i.strip()
    if search in i.lower():
        print("Word found in sentence:", i,)
    else:
        print("Word not found in the list.")