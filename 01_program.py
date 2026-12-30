def reverse(arr, l, r):
    while l < r:
        arr[l], arr[r] = arr[r], arr[l]
        l += 1
        r -= 1

arr = [1, 2, 3, 4, 5]
k = 2
n = len(arr)
k = k % n

reverse(arr, 0, n-1)   # full reverse
reverse(arr, 0, k-1)   # first k reverse
reverse(arr, k, n-1)   # remaining reverse

print("Right rotated:", arr)
def reverse(arr, l, r):
    while l < r:
        arr[l], arr[r] = arr[r], arr[l]
        l += 1
        r -= 1

arr = [1, 2, 3, 4, 5]
k = 2
n = len(arr)
k = k % n

reverse(arr, 0, n-1)   # full reverse
reverse(arr, 0, k-1)   # first k reverse
reverse(arr, k, n-1)   # remaining reverse

print("Right rotated:", arr)
def reverse(arr, l, r):
    while l < r:
        arr[l], arr[r] = arr[r], arr[l]
        l += 1
        r -= 1

arr = [1, 2, 3, 4, 5]
k = 2
n = len(arr)
k = k % n

reverse(arr, 0, n-1)   # full reverse
reverse(arr, 0, k-1)   # first k reverse
reverse(arr, k, n-1)   # remaining reverse

print("Right rotated:", arr)

