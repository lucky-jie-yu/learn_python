#二分查找
## 递归实现：返回 x 在 arr 中的索引，如果不存在返回 -1
def _find(arr, l , r, num):
    if r < l:
        return -1
    mid = l + (r - l) // 2
    if arr[mid] == num:
        return mid
    elif arr[mid] > num:
        return _find(arr, l, mid - 1, num)
    else:
        return _find(arr, mid + 1, r, num)

if __name__ == "__main__":
    arr = [2, 3, 4, 10, 40]
    x = 10
    ans = _find(arr, 0, len(arr) - 1, x)
    print(ans)