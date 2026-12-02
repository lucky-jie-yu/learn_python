#给定一个字典，然后按键(key)或值(value)对字典进行排序。
#对key进行排序
def fun(dict):
    for i in sorted(dict):
        print((i, dict[i]), end=" ")
#对value排序
def fun1(dict):
    print(sorted(dict.items(), key= lambda kv : (kv[1], kv[0])))


if __name__ == "__main__":
    dict = {"yujie" : 25, "yuyang" : 23, "yuheng": 20}
    fun(dict)
    print()
    fun1(dict)