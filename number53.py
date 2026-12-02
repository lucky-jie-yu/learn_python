#使用exec()执行字符串代码
def exec_code():
    LOC = """
def fun(x):
    if x == 0:
        return 0
    elif x == 1:
        return 1
    elif x == 2:
        return 1
    else:
        return fun(x - 1) + fun(x - 2)
print(fun(5))
"""
    ns = {}
    exec(LOC, ns)
if __name__ == "__main__":
    exec_code()
