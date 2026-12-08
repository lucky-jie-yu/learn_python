#numpy算术函数
"""
NumPy 算术函数包含简单的加减乘除: add()，subtract()，multiply() 和 divide()。

需要注意的是数组必须具有相同的形状或符合数组广播规则。
"""
import numpy as np
a = np.arange(9, dtype = np.float64).reshape(3, 3)
print(f"第一个数组：{a}")
b = np.array([10, 10, 10])
print(f"第二个数组：{b}")
print(f"两个数组相加的结果：{np.add(a, b)}")
print(f"两个数组相减的结果：{np.subtract(a, b)}")
print(f"两个数组相乘的结果：{np.multiply(a, b)}")
print(f"两个数组相除的结果：{np.divide(a ,b)}")

print("-------------------------------------------------------------------")
#numpy.reciprocal() 函数返回参数逐元素的倒数。如 1/4 倒数为 4/1。
c = np.array([0.25,  1.33,  1,  100])
print(f"原来的数组是：{c}")
print(f"倒数数组是：{np.reciprocal(c)}")

print("----------------------------------------------------------------------")
#numpy.power() 函数将第一个输入数组中的元素作为底数，计算它与第二个输入数组中相应元素的幂
d = np.array([10,100,1000])
print(f"原来的数组是：{d}")
print(f"调用power函数后的数组：{np.power(d, 2)}")
e = np.array([1, 2, 3])
print(f"调用power函数，指数是数组形式：{np.power(d, e)}")

print("-----------------------------------------------------------------------------")
#numpy.mod() 计算输入数组中相应元素的相除后的余数。 函数 numpy.remainder() 也产生相同的结果。
f = np.array([10, 20 , 30])
g = np.array([3, 5, 7])
print(f"f是：{f}, g是：{g}")
print(f"调用mod函数：{np.mod(f, g)}")
print(f"调用remainder函数：{np.remainder(f, g)}")