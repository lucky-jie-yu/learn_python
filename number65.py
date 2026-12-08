#线性查找
def _find(arr, num):
    l = len(arr)
    for i in range(l):
        if arr[i] == num:
            return i
    return -1

if __name__ == "__main__":
    arr = ['A', 'B', 'C', 'D', 'E']
    x = 'D'
    ans = _find(arr, x)
    print(ans)