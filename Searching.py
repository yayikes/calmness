def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


# ------------------ Main Program ------------------

print("Enter customer account IDs separated by spaces:")
arr = list(map(int, input().split()))

print("\nEnter the account ID to search:")
target = int(input())

print("\nChoose search method:")
print("1. Linear Search")
print("2. Binary Search")

choice = int(input("\nEnter choice (1 or 2): "))

if choice == 1:
    result = linear_search(arr, target)
    method = "Linear Search"
elif choice == 2:
    arr.sort()  # required for binary search
    result = binary_search(arr, target)
    method = "Binary Search"
else:
    print("Invalid choice!")
    exit()

# Output
print(f"\n--- {method} Result ---")
if result != -1:
    print(f"Account ID {target} found at index {result}.")
else:
    print(f"Account ID {target} not found.")
