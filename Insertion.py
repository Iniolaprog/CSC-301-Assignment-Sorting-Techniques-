def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

arr = [5, 8, 16, 10, 3, 1, 4]
print(insertion_sort(arr))
# Output: [1, 3, 4, 5, 8, 10, 16]# Insertion Sort Implementation in Python

# Time Complexity:
# Best case: O(n) (already sorted)
# Average case: O(n²)
# Worst case: O(n²)