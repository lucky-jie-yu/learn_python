#numpy IO
#numpy.save() 函数将数组保存到以 .npy 为扩展名的文件中。
#numpy.save(file, arr, allow_pickle=True, fix_imports=True)
import numpy as np
a = np.array([1, 2, 3])  #一维数组(3,)
np.save('outfile.npy', a)
## 保存到 outfile2.npy 文件上，如果文件路径末尾没有扩展名 .npy，该扩展名会被自动加上
np.save('outfile2', a)
#可以使用 load() 函数来读取数据就可以正常显示了
b = np.load("outfile.npy")
print(b)

print("----------------------------------------------------------------------")
#numpy.savez() 函数将多个数组保存到以 npz 为扩展名的文件中
#numpy.savez(file, *args, **kwds)
a2 = np.array([[1, 2, 3], [4 ,5 ,6]])
b2 = np.arange(0, 1.0, 0.1)
c2 = np.sin(b)
np.savez("runoob.npz", a2, b2, sin_arr = c2)
r = np.load("runoob.npz")
print(f"查看各个数组的名称：{r.files}")
print(f"数组a2:{r["arr_0"]}")
print(f"数组b2:{r["arr_1"]}")
print(f"数组c2:{r["sin_arr"]}")

print("-----------------------------------------------------------------------")
#savetxt() 函数是以简单的文本文件格式存储数据，对应的使用 loadtxt() 函数来获取数据
"""
np.loadtxt(FILENAME, dtype=int, delimiter=' ')
np.savetxt(FILENAME, a, fmt="%d", delimiter=",")
参数 delimiter 可以指定各种分隔符、针对特定列的转换器函数、需要跳过的行数等
"""
a3 = np.array([1, 2, 3, 4, 5])
np.savetxt('out.txt', a3)
b3 = np.loadtxt('out.txt')

print(b3)

a4 = np.arange(0, 10, 0.5).reshape(4, -1)
print(f"a4:{a4}")
np.savetxt('out2.txt', a4, fmt = "%d", delimiter=",")  ## 改为保存为整数，以逗号分隔
b4 = np.loadtxt('out2.txt', delimiter=",")
print(b4)
