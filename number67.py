#快速排序
def partition(arr, low, high):
    pivot = arr[low]
    i = low
    for j in range(low + 1, high + 1):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i], arr[low] = arr[low], arr[i]
    return i

def quick_sort(arr, low, high):
    if low >= high:
        return
    p = partition(arr, low, high)
    quick_sort(arr, low , p -1)
    quick_sort(arr, p + 1, high)

if __name__ == "__main__":
    arr = [10, 7, 8, 9, 1, 5]
    print(f"排序前：{arr}")
    quick_sort(arr, 0, len(arr) - 1)
    print(f"排序后：{arr}")
