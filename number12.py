#numpy位运算
import numpy as np
a1 = np.array([True, False, True], dtype = "bool")
b1 = np.array([False, True, False], dtype = "bool" )


result_and = np.bitwise_and(a1, b1) #按位与
result_or = np.bitwise_or(a1, b1)
result_xor = np.bitwise_xor(a1, b1)
result_not = np.bitwise_not(a1)

print(f"按位与：{result_and}") #[False False False]
print(f"按位或：{result_or}") #[ True  True  True]
print(f"按位异或：{result_xor}")  #[ True  True  True]
print(f"按位非：{result_not}")  #  [False  True False]

#按位取反
a2 = np.invert(np.array([1, 2], dtype = np.int8))
print(f"按位取反：{a2}") # [-2 -3]

#左移操作
a3 = np.left_shift(5, 2)
print(f"左移结果：{a3}") #20

#右移操作
a4 = np.right_shift(10 ,1)
print(f"右移结果：{a4}")  #5


print("-----------------------------------------------------")
#bitwise_and() 函数对数组中整数的二进制形式执行位与运算

print(f"13的二进制：{bin(13)}, 17的二进制：{bin(17)}")
print(f"13和17的位与：{np.bitwise_and(13,17)}")
print(f"13和17的位或：{np.bitwise_or(13,17)}")

print("-----------------------------------------------------------")
# invert() 函数对数组中整数进行位取反运算，即 0 变成 1，1 变成 0。
print(f"13的二进制取反：{np.invert(np.array([13], dtype = np.uint8))}")
print(f"13的二进制表示：{np.binary_repr(13, width = 8)}")
print(f"242的二进制表示：{np.binary_repr(242, width = 8)}")

print("-----------------------------------------------------------------------------")
#left_shift() 函数将数组元素的二进制形式向左移动到指定位置，右侧附加相等数量的 0
print(f"将10左移2位：{np.left_shift(10, 2)}")
print(f"10的二进制表示：{np.binary_repr(10, width = 8)}")
print(f"40的二进制表示：{np.binary_repr(40, width = 8)}")
print("-------------------------------------------------------------------------------")
#right_shift() 函数将数组元素的二进制形式向右移动到指定位置，左侧附加相等数量的 0。
print(f"将40右移两位：{np.right_shift(40, 2)}")
print(f"40的二进制表示：{np.binary_repr(40, width = 8)}")
print(f"10的二进制表示：{np.binary_repr(10 ,width = 8)}")