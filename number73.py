#希尔排序
def xier_sort(arr):
    l = len(arr)
    gap = l // 2
    while gap > 0:
        for i in range(gap, l):
            key = arr[i]
            j = i - gap
            while j >= 0 and key < arr[j]:
                arr[j + gap] = arr[j]
                j -= gap
            arr[j + gap] = key
        gap //= 2

if __name__ == "__main__":
    arr = [ 12, 11, 13, 5, 6, 7]
    print(f"排序前：{arr}")
    xier_sort(arr)
    print(f"排序后：{arr}")