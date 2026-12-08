#冒泡排序
def bubble_sort(arr):
    l = len(arr)
    flag = False
    for j in range(l):
        for i in range(l - j - 1):
            if arr[i + 1] < arr[i]:
                arr[i + 1], arr[i] = arr[i], arr[i + 1]
                flag = True
            if flag == False:
                return

if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    print(f"排序前的数组：{arr}")
    bubble_sort(arr)
    print(f"排序后的数组：{arr}")