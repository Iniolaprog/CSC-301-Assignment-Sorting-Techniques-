def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

arr = [5, 8, 16, 10, 3, 1, 4]
print(quick_sort(arr))
# Output: [1, 3, 4, 5, 8, 10, 16]# Quick Sort Implementation in Python

# Time Complexity:
# Best case: O(n log n)
# Average case: O(n log n)
# Worst case: O(n²) (bad pivot choice)