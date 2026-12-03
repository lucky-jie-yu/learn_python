#numpy数组操作

#修改数组形状
#np.reshape
import numpy as np
a1 = np.arange(8)
print(f"原数组是：{a1}")
b1 = a1.reshape(2, 4)
print(f"修改后的数组是：{b1}")

print('----------------------------')
#numpy.ndarray.flat 是一个数组元素迭代器，
a2 = np.arange(9).reshape(3, 3)
for row in a2:
    print(row)
    ##对数组中每个元素都进行处理，可以使用flat属性，该属性是一个数组元素迭代器：
for element in a2.flat:
    print(element)

print('--------------------------------')
#numpy.ndarray.flatten 返回一份数组拷贝，对拷贝所做的修改不会影响原始数组
a3 = np.arange(8).reshape(2, 4)
print(f"原数组：{a3}")
print('----------------------------------------')
b3 = a3.flatten() #默认按行展开，‘C’按行展开，‘F’按列展开，‘A’按原顺序展开，‘K’按元素在内存中出现的顺序
print(b3)
print('-----------------------------------------')
c3 = a3.flatten(order = 'F')
print(c3)
print('----------------------------------')
d3 = a3.flatten(order = 'A')
print(d3)
print('-----------------------------------------')
e3 = a3.flatten(order = 'K')
print(e3)

print('--------------------------------------------')
"""
numpy.ravel() 展平的数组元素，顺序通常是"C风格"，返回的是数组视图（view，有点类似 C/C++引用reference的意味），修改会影响原始数组。
"""
a4 = np.arange(8).reshape(2, 4)
print(f"原数组：{a4}")
#默认按行
print(f"按行查看{a4.ravel()}")
#指定按列
print(f"按列查看{a4.ravel(order = 'F')}")

print('-------------------------------------------------------------')
#翻转数组
"""
numpy.transpose 函数用于对换数组的维度,numpy.transpose(arr, axes),arr：要操作的数组
axes：整数列表，对应维度，通常所有维度都会对换。
"""
a5 = np.arange(8).reshape(2, 4)
print(f"转换前：{a5}")
print(f"对换后的数组：{np.transpose(a5)}")
print('----------------------------------------------------------')
#numpy.ndarray.T 类似 numpy.transpose
a6 = np.arange(12).reshape(3, 4)
print(f"转置前的数组：{a6}")
print(f"转置后的数组：{a6.T}")

print('-----------------------------------------------------------------')
"""
numpy.rollaxis 函数向后滚动特定的轴到一个特定位置，格式如下：

numpy.rollaxis(arr, axis, start)
参数说明：

arr：数组
axis：要向后滚动的轴，其它轴的相对位置不会改变
start：默认为零，表示完整的滚动。会滚动到特定位置。
"""
a7 = np.arange(8).reshape(2, 2, 2) #创建3维数组
print(f"原数组：{a7}")
print(f"获取数组中的一个值：{np.where(a7 == 6)}")  #打印6的坐标位置，输出：(array([1]), array([1]), array([0]))
print(a7[1, 1, 0])

## 将轴 2 滚动到轴 0
b7 = np.rollaxis(a7, 2, 0)#原来的轴是(0,1 ,2),移动后的轴是(2, 0, 1),np.rollaxis(a7, 2, 0) 就是把原数组的最后一个维度移动到最前面，其他维度保持原来的相对顺序。
print(f"滚动前的数组：{a7}")
print(f"滚动后的数组：{b7}")

print("-----------------------------------------")
#np.swapaxes
#np.swapaxes(arr,axis1,axis2)
a8 = np.arange(8).reshape(2,2,2)
print(f"滚动前的数组：{a8}")
b8 = np.swapaxes(a8, 2, 0)
print(f"滚动后的数组：{b8}")


print("---------------------------------------------")
"""
numpy.broadcast
numpy.broadcast 用于模仿广播的对象，它返回一个对象，该对象封装了将一个数组广播到另一个数组的结果。

该函数使用两个数组作为输入参数
"""

a9 = np.array([[1], [2], [3]])
b9 = np.array([4,5,6])
#对b9广播a9
b10 = np.broadcast(a9, b9)
# 它拥有 iterator 属性，基于自身组件的迭代器元组

print("对b9广播a9",end=" ")
row, col = b10.iters
"""
b10.iters 是一个元组，里面有两个迭代器，顺序对应传给 np.broadcast(a9, b9) 的参数顺序：

第一个迭代器对应 a9 的广播视图

第二个迭代器对应 b9 的广播视图
a9展平1, 1, 1, 2, 2, 2, 3, 3, 3
b9展平4, 5, 6, 4, 5, 6, 4, 5, 6
"""
print(next(row), next(col))

## shape 属性返回广播对象的形状
print(f"广播对象形状{b10.shape}") #NumPy 广播从右往左对齐维度：输出3,3

#手动使用broadcast将a9和b9相加
b10 = np.broadcast(a9, b9)
c = np.empty(b10.shape)
print ('手动使用 broadcast 将 x 与 y 相加：')
print (c.shape)
c.flat = [u + v for (u,v) in b10]
print(f"手动相加结果：{c}")
print(f"a9与b9的和：{a9 + b9}")

print("--------------------------")
"""
numpy.broadcast_to 函数将数组广播到新形状。它在原始数组上返回只读视图。 它通常不连续。 如果新形状不符合 NumPy 的广播规则，该函数可能会抛出ValueError
"""
A1 = np.arange(4).reshape(1, 4)
B1 = np.broadcast_to(A1, (4, 4))
print(f"广播后的数组：{B1}")

print("--------------------------------------------------------")
#numpy.expand_dims 函数通过在指定位置插入新的轴来扩展数组形状
A2 = np.array([[1,2], [3,4]])
print(f"扩展前的数组：{A2}")
B2 = np.expand_dims(A2, axis = 0)
print(f"扩展后的数组：{B2}")
print(f"原数组nidm：{A2.ndim},扩展后数组ndim：{B2.ndim}")
print(f"原数组形状：{A2.shape}, 扩展后数组形状：{B2.shape}")


print("------------------------------------------------------------")
#numpy.squeeze 函数从给定数组的形状中删除一维的条目
A3 = np.arange(9).reshape(1, 3, 3)
print(f"原数组：{A3}")
B3 = np.squeeze(A3)
print(f"修改后的数组是：{B3}")
print(f"原数组形状：{A3.shape}, 修改后数组形状：{B3.shape}")

print("-------------------------------------------------------------")
#numpy.concatenate 函数用于沿指定轴连接相同形状的两个或多个数组,不增加维度

A4 = np.array([[1,2], [3,4]])
B4 = np.array([[5,6], [7,8]])
C4 = np.concatenate((A4, B4))
print(f"连接0维后的数组是：{C4}")
D4 = np.concatenate((A4, B4), axis = 1)
print(f"连接一维后的数组是：{D4}")

print("---------------------------------------")
#numpy.stack 函数用于沿新轴连接数组序列，增加维度
A5 = np.array([[1,2], [3 ,4]])
B5 = np.array([[5, 6], [7 ,8]])
print(f"连接0维后的数组:{np.stack((A5, B5), axis = 0)}")
print(f"连接1维后的数组：{np.stack((A5, B5), axis = 1)}")

print("-------------------------------------------------------")
"""
numpy.hstack 是 numpy.concatenate 的便捷封装，用于沿着第二轴（axis=1）水平堆叠数组。

numpy.hstack 会将一维数组视为列向量进行拼接，等价于 numpy.concatenate([numpy.atleast_1d(arr) for arr in arrays], axis=1)（当所有数组维度 ≥2 时，直接沿 axis=1 拼接）。
"""
A6 = np.array([[1, 2], [3, 4]])
A7 = np.array([[5, 6], [7, 8]])
print(f"水平堆叠后的数组：{np.hstack((A6, A7))}")


print("--------------------------------------------------------")
"""
numpy.vstack
numpy.vstack 是 numpy.concatenate 的便捷封装，用于沿着第一轴（axis=0）垂直堆叠数组。

numpy.vstack 会自动将一维数组提升为二维行向量，再在垂直方向拼接，等价于 numpy.concatenate([numpy.atleast_2d(arr) for arr in arrays], axis=0)。
"""
A8 = np.array([[1, 2], [3, 4]])
A9 = np.array([[5, 6], [7, 8]])
print(f"垂直拼接后的数组：{np.vstack((A8, A9))}")


print("------------------------------------------------------------")
"""
numpy.split
numpy.split 函数沿特定的轴将数组分割为子数组
"""
A10 = np.arange(9)
print(f"平均切分：{np.split(A10, 3)}")
print(f"按指定位置分割：{np.split(A10, [4,7])}")

print("-------------------------------------------------")
#axis 为 0 时在水平方向分割，axis 为 1 时在垂直方向分割
A11 = np.arange(16).reshape(4, 4)
#默认分割轴为0轴
print(f"0轴分割：{np.split(A11, 2)}")
print(f"沿水平方向分割：{np.split(A11, 2, 1)}")
print(f"沿水平方向分割：{np.hsplit(A11, 2)}")
print(f"沿垂直方向分割：{np.vsplit(A11,2)}")

