#选择排序
def selection_sort(arr):
    l = len(arr)
    for i in range(l):
        _min = arr[i]
        pos = i
        for j in range(i + 1, l):
            if arr[j] < _min:
                _min = arr[j]
                pos = j
        arr[i], arr[pos] = arr[pos], arr[i]
if __name__ == "__main__":
    arr = [64, 25, 12, 22, 11]
    print(f"排序前的数组：{arr}")
    selection_sort(arr)
    print(f"排序后的数组：{arr}")
