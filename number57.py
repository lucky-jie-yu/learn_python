#: 字典列表排序
if __name__ == "__main__":
    lis = [{"name": "Taobao", "age": 100},
           {"name": "Runoob", "age": 7},
           {"name": "Google", "age": 100},
           {"name": "Wiki", "age": 200}]
    print("按age排序：")
    print(sorted(lis, key= lambda i : i["age"]))

    print("先按age，后按name排序")
    print(sorted(lis, key = lambda i : (i["age"], i["name"])))

    print("按age降序排序")
    print(sorted(lis, key = lambda i : i["age"], reverse = True))