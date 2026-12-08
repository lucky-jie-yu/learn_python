#插入排序
def insertSort(arr):
   l = len(arr)
   for i in range(1, l):
       key = arr[i]
       j = i - 1
       while j >= 0 and key < arr[j]:
           arr[j + 1 ] = arr[j]
           j -= 1
       arr[j + 1] = key

if __name__ == "__main__":
    arr = [12, 11, 13, 5, 6]
    print(f"排序前的数组：{arr}")
    insertSort(arr)
    print(f"排序后的数组：{arr}")




