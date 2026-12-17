#numpy字节交换
#numpy.ndarray.byteswap() 函数将 ndarray 中每个元素中的字节进行大小端转换
import numpy as np

A = np.array([1, 256, 8755], dtype=np.int16)
print(A)
print(list(map(hex, A)))
print(A.byteswap(inplace=True))
print(list(map(hex, A)))