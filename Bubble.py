def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

arr = [5, 8, 16, 10, 3, 1, 4]
print(bubble_sort(arr))
# Output: [1, 3, 4, 5, 8, 10, 16]# Bubble Sort Implementation in Python

# Time Complexity:
# Worst case: O(n²)
# Average case: O(n²)
# Best case: O(n) (if already sorted, with optimization)