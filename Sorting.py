# Selection Sort Function
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


# Bubble Sort Function
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# ---- USER INPUT ----
salaries = []
count = int(input("How many employee salaries do you want to enter? "))

for i in range(count):
    salary = float(input(f"Enter salary #{i+1}: "))
    salaries.append(salary)

# Make separate lists WITHOUT using copy()
sel_list = salaries[:]     # duplicate using slicing
bubble_list = salaries[:]  # duplicate using slicing

# Sorting using Selection Sort
sel_sorted = selection_sort(sel_list)
print("\nSalaries sorted using Selection Sort:")
print(sel_sorted)

# Sorting using Bubble Sort
bubble_sorted = bubble_sort(bubble_list)
print("\nSalaries sorted using Bubble Sort:")
print(bubble_sorted)

# Display Top 5 Highest Salaries
print("\nTop Five Highest Salaries:")
top_five = sel_sorted[-5:]  # last 5 values are highest
for salary in reversed(top_five):
    print(salary)
