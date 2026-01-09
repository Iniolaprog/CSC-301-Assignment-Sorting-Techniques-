def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

arr = [5, 8, 16, 10, 3, 1, 4]
print(merge_sort(arr))
# Output: [1, 3, 4, 5, 8, 10, 16]# Merge Sort Implementation in Python

# Time Complexity:
# Best case: O(n log n)
# Average case: O(n log n)
# Worst case: O(n log n)