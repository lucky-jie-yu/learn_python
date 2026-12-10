#归并排序
def merge(arr1, arr2):
    l1 = len(arr1)
    l2 = len(arr2)
    ans = []
    i = j = 0
    while i < l1 and j < l2:
        if arr1[i] <= arr2[j]:
            ans.append(arr1[i])
            i += 1
        else:
            ans.append(arr2[j])
            j += 1
    ans.extend(arr1[i :])
    ans.extend(arr2[j :])
    return ans

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

if __name__ == "__main__":
    arr =  [12, 11, 13, 5, 6, 7]
    print(f"排序前：{arr}")
    res = merge_sort(arr)
    print(f"排序后：{res}")