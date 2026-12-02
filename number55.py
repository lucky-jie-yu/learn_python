#给定一个字符串，从头部或尾部截取指定数量的字符串，然后将其翻转拼接
def fun(s, op, n):
    ans = ""
    if op == 1:
        ans = s[:n][::-1] + s[n:] #先截取再翻转
    elif op == 2:
        l = len(s)
        ans = s[:l - n] + s[l - n:][::-1] #先截取再翻转
    return ans

if __name__ == "__main__":
    s = input("请输入字符串：")
    op = int(input("请输入是是从头部截取还是尾部截取（1是头部2是尾部）："))
    n = int(input("请输入截取的数量："))
    print(f"原字符串：{s}")
    res = fun(s, op, n)
    print(f"修改后的字符串：{res}")


