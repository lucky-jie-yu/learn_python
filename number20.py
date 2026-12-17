#NumPy 矩阵库(Matrix)
"""
matlib.empty() 函数返回一个新的矩阵，语法格式为：

numpy.matlib.empty(shape, dtype, order)
参数说明：

shape: 定义新矩阵形状的整数或整数元组
Dtype: 可选，数据类型
order: C（行序优先） 或者 F（列序优先）
"""
#注：matlib已经被弃用，直接用ndarray就行
import numpy as np
import numpy.matlib
print(np.matlib.empty((2, 2)))
