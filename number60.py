#合并字典
#使用update()方法
def merge(dict1, dict2):
    return dict2.update(dict1)
#使用 **，函数将参数以字典的形式导入
def merge2(dict1, dict2):
    res = {**dict1, **dict2}
    return res


if __name__ == "__main__":
    dict1 = {"a" : 1, "b" : 2, "c" : 3}
    dict2 = {"d" : 4, "e" : 5}
    dict3 = {"f" : 6, "g" : 7}
    #输出None
    print(f"合并后的字典：{merge(dict1, dict2)}")
    print(dict2)
    print(f"第二种方法：{merge2(dict1, dict3)}")
