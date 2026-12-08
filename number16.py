#numpy统计函数
#numpy.amin() 用于计算数组中的元素沿指定轴的最小值。
"""
numpy.amin() 用于计算数组中的元素沿指定轴的最小值。

numpy.amin(a, axis=None, out=None, keepdims=<no value>, initial=<no value>, where=<no value>)
参数说明：

a: 输入的数组，可以是一个NumPy数组或类似数组的对象。
axis: 可选参数，用于指定在哪个轴上计算最小值。如果不提供此参数，则返回整个数组的最小值。可以是一个整数表示轴的索引，也可以是一个元组表示多个轴。
out: 可选参数，用于指定结果的存储位置。
keepdims: 可选参数，如果为True，将保持结果数组的维度数目与输入数组相同。如果为False（默认值），则会去除计算后维度为1的轴。
initial: 可选参数，用于指定一个初始值，然后在数组的元素上计算最小值。
where: 可选参数，一个布尔数组，用于指定仅考虑满足条件的元素。
numpy.amax() 用于计算数组中的元素沿指定轴的最大值。

numpy.amax(a, axis=None, out=None, keepdims=<no value>, initial=<no value>, where=<no value>)
参数说明：

a: 输入的数组，可以是一个NumPy数组或类似数组的对象。
axis: 可选参数，用于指定在哪个轴上计算最大值。如果不提供此参数，则返回整个数组的最大值。可以是一个整数表示轴的索引，也可以是一个元组表示多个轴。
out: 可选参数，用于指定结果的存储位置。
keepdims: 可选参数，如果为True，将保持结果数组的维度数目与输入数组相同。如果为False（默认值），则会去除计算后维度为1的轴。
initial: 可选参数，用于指定一个初始值，然后在数组的元素上计算最大值。
where: 可选参数，一个布尔数组，用于指定仅考虑满足条件的元素。

"""
import numpy as np
a = np.array([[3,7,5],[8,4,3],[2,4,9]])
print(f"原数组是：{a}")
print(f"调用amin函数：{np.amin(a , 0)}")
print(f"调用amax函数：{np.amax(a, 1)}")

print("---------------------------------------------------------------------------------------------------")
"""
numpy.ptp() 函数计算数组中元素最大值与最小值的差（最大值 - 最小值）。

numpy.ptp(a, axis=None, out=None, keepdims=<no value>, initial=<no value>, where=<no value>)
参数说明：

a: 输入的数组，可以是一个 NumPy 数组或类似数组的对象。
axis: 可选参数，用于指定在哪个轴上计算峰-峰值。如果不提供此参数，则返回整个数组的峰-峰值。可以是一个整数表示轴的索引，也可以是一个元组表示多个轴。
out: 可选参数，用于指定结果的存储位置。
keepdims: 可选参数，如果为 True，将保持结果数组的维度数目与输入数组相同。如果为 False（默认值），则会去除计算后维度为1的轴。
initial: 可选参数，用于指定一个初始值，然后在数组的元素上计算峰-峰值。
where: 可选参数，一个布尔数组，用于指定仅考虑满足条件的元素。
"""
b = np.array([[3,7,5],[8,4,3],[2,4,9]])
print(f"原数组是：{b}")
print(f"调用ptp之后的数组是(0轴）：{np.ptp(b, 0)}")
print(f"调用ptp之后的数组是(1轴）：{np.ptp(b, 1)}")

print("-------------------------------------------------------------------------------------------------")
"""
百分位数是统计中使用的度量，表示小于这个值的观察值的百分比。 函数numpy.percentile()接受以下参数。

numpy.percentile(a, q, axis)
参数说明：

a: 输入数组
q: 要计算的百分位数，在 0 ~ 100 之间
axis: 沿着它计算百分位数的轴
"""
c = np.array([[10, 7, 4], [3, 2, 1]])
print(f"原数组是：{c}")
print(f"调用percentile之后的数是（默认）：{np.percentile(c, 50)}") #默认会先展平，再计算中位数
print(f"调用percentile之后的数组(0轴）：{np.percentile(c, 50, axis = 0)}")
print(f"调用percentile之后的数组(1轴）：{np.percentile(c, 50, axis = 1)}")

print("---------------------------------------------------------------------------------------------------")
"""
numpy.median() 函数用于计算数组 a 中元素的中位数（中值）

numpy.median(a, axis=None, out=None, overwrite_input=False, keepdims=<no value>)
参数说明：

a: 输入的数组，可以是一个 NumPy 数组或类似数组的对象。
axis: 可选参数，用于指定在哪个轴上计算中位数。如果不提供此参数，则计算整个数组的中位数。可以是一个整数表示轴的索引，也可以是一个元组表示多个轴。
out: 可选参数，用于指定结果的存储位置。
overwrite_input: 可选参数，如果为True，则允许在计算中使用输入数组的内存。这可能会在某些情况下提高性能，但可能会修改输入数组的内容。
keepdims: 可选参数，如果为True，将保持结果数组的维度数目与输入数组相同。如果为False（默认值），则会去除计算后维度为1的轴。
"""
d = np.array([[30,65,70],[80,95,10],[50,90,60]])
print(f"原数组是：{d}")
print(f"调用median函数之后(默认）：{np.median(d)}")#10,30,50,60,65,70,80,90,95
print(f"调用median函数之后(0轴）：{np.median(d, 0)}")
print(f"调用median函数之后(1轴）：{np.median(d,1)}")

print("---------------------------------------------------------------------------------------------")
"""
numpy.mean()
numpy.mean() 函数返回数组中元素的算术平均值，如果提供了轴，则沿其计算。

算术平均值是沿轴的元素的总和除以元素的数量。

numpy.mean(a, axis=None, dtype=None, out=None, keepdims=<no value>)
参数说明：

a: 输入的数组，可以是一个 NumPy 数组或类似数组的对象。
axis: 可选参数，用于指定在哪个轴上计算平均值。如果不提供此参数，则计算整个数组的平均值。可以是一个整数表示轴的索引，也可以是一个元组表示多个轴。
dtype: 可选参数，用于指定输出的数据类型。如果不提供，则根据输入数据的类型选择合适的数据类型。
out: 可选参数，用于指定结果的存储位置。
keepdims: 可选参数，如果为True，将保持结果数组的维度数目与输入数组相同。如果为False（默认值），则会去除计算后维度为1的轴。
"""
e = np.array([[1,2,3],[3,4,5],[4,5,6]])
print(f"原数组是：{e}")
print(f"调用mean之后(默认）：{np.mean(e)}")
print(f"调用mean之后(0轴）：{np.mean(e, 0)}")
print(f"调用mean之后(1轴）：{np.mean(e, 1)}")

print("-----------------------------------------------------------------------------------------------------")
"""
numpy.average() 函数根据在另一个数组中给出的各自的权重计算数组中元素的加权平均值。
numpy.average(a, axis=None, weights=None, returned=False)
参数说明：

a: 输入的数组，可以是一个 NumPy 数组或类似数组的对象。
axis: 可选参数，用于指定在哪个轴上计算加权平均值。如果不提供此参数，则计算整个数组的加权平均值。可以是一个整数表示轴的索引，也可以是一个元组表示多个轴。
weights: 可选参数，用于指定对应数据点的权重。如果不提供权重数组，则默认为等权重。
returned: 可选参数，如果为True，将同时返回加权平均值和权重总和。
"""
f = np.array([[1,2,3,4], [5, 6, 7, 8]])
print(f"原数组：{f}")
print(f"调用average之后(默认）：{np.average(f)}")
print(f"调用average之后(0轴) : {np.average(f, 0)}")
print(f"调用average之后(1轴) : {np.average(f, 1)}")
weight = np.array([[4,3,2,1], [4, 3, 2, 1]])
print(f"有权重:{np.average(f, weights = weight)}")
# 如果 returned 参数设为 true，则返回权重的和
print ('权重的和：')
print (np.average(f,weights =  weight, returned =  True))

print("----------------------------------------------")
#标准差
print(f"标准差：{np.std([1, 2, 3, 4])}")

#方差
print(f"方差：{np.var([1, 2, 3, 4])}")