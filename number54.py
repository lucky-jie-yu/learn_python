#字符串翻转
#使用reversed+join
def fun1():
    s = input("请输入字符串：")
    print(f"翻转前字符串是：{s}")
    s = "".join(reversed(s))
    print(f"翻转后字符串是：{s}")
#使用切片
def fun2():
    s = input("请输入字符串：")
    print(f"翻转前字符串是：{s}")
    s = s[: : -1]
    print(f"翻转后字符串是：{s}")

if __name__ == "__main__":
    select = int(input("请输入1或2选择计算方式："))
    if select == 1:
        fun1()
    else:
        fun2()