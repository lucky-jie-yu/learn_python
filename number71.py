#堆排序
#下沉操作
def sift_down(arr, i, size):
    while i < size:
        largest = i
        left = i * 2 + 1
        right = i * 2 + 2
        if left < size and arr[left] > arr[largest]:
            largest = left
        if right < size and arr[right] > arr[largest]:
            largest = right
        if largest == i:
            break
        arr[i], arr[largest] = arr[largest], arr[i]
        i = largest

#堆排序
def heap_sort(arr):
    #先建立大根堆
    for i in range(len(arr) // 2, -1, -1):
        sift_down(arr, i, len(arr))

    for end in range(len(arr) - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        sift_down(arr, 0, end)

if __name__ == "__main__":
    arr = [ 12, 11, 13, 5, 6, 7]
    print(f"排序前：{arr}")
    heap_sort(arr)
    print(f"排序后：{arr}")