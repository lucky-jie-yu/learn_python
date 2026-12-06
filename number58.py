#计算字典值之和
def _sum(mydict):
    s = 0
    for i in mydict:
        s += mydict[i]
    return s

if __name__ == "__main__":
    mydict = {"a" : 1, "b": 2, "c" : 3}
    print(_sum(mydict))