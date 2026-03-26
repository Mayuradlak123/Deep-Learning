def binary_search(arr, left, right, target):
    # Base case: element not found
    if left > right:
        return -1

    mid = (left + right) // 2

    # If element is present at mid
    if arr[mid] == target:
        return mid

    # If target is smaller, search left half
    elif target < arr[mid]:
        return binary_search(arr, left, mid - 1, target)

    # If target is larger, search right half
    else:
        return binary_search(arr, mid + 1, right, target)


# Example usage
arr = [2, 5, 8, 12, 16, 23, 38, 56]
target = 23

result = binary_search(arr, 0, len(arr) - 1, target)

if result != -1:
    print(f"Element found at index {result}")
else:
    print("Element not found")
