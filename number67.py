#快速排序
def partition(arr, l , r):
    i = l - 1
    pivot = arr[r]
    for j in range(l, r):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[r] = arr[r], arr[i + 1]
    return i + 1
def quick_sort(arr, l, r):
    if l < r:
        pivot = partition(arr, 0, len(arr) - 1)
        quick_sort(arr, l, pivot - 1)
        quick_sort(arr, pivot + 1, r)

if __name__ == "__main__":
    arr = [10, 7, 8, 9, 1, 5]
    print(f"排序前的数组：{arr}")
    quick_sort(arr, 0, len(arr) - 1)
    print(f"排序后的数组：{arr}")
