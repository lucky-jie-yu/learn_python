#计数排序
def count_sort(arr):
    _max = max(arr)
    count = [0] * (_max + 1)
    for num in arr:
        count[num] += 1
    ans = []
    for i in range(_max + 1):
        ans.extend([i] * count[i])
    return ans

if __name__ == "__main__":
    arr = [ 12, 11, 13, 5, 6, 7]
    print(f"排序前：{arr}")
    res = count_sort(arr)
    print(f"排序后：{res}")