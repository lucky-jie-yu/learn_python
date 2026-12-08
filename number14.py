#NumPy 提供了标准的三角函数：sin()、cos()、tan()
import numpy as np
a = np.array([0, 30, 45, 60 , 90])
print(f"不同角度的正弦值：{np.sin(a*np.pi/180)}")
print(f"不同角度的余献值：{np.cos(a*np.pi/100)}")
print(f"不同角度的正切值：{np.tan(a*np.pi/180)}")

print("---------------------------------------------------------")
"""
arcsin，arccos，和 arctan 函数返回给定角度的 sin，cos 和 tan 的反三角函数。

这些函数的结果可以通过 numpy.degrees() 函数将弧度转换为角度。
"""
b = np.array([0, 30, 45, 60 , 90])
sin = np.sin(b*np.pi/180) #转成sin值
inv = np.arcsin(sin) #转成弧度
print(f"转成角度：{np.degrees(inv)}")

print("--------------------------------------------------------------")
#numpy.around() 函数返回指定数字的四舍五入值
"""
numpy.around(a,decimals)
参数说明：

a: 数组
decimals: 舍入的小数位数。 默认值为0。 如果为负，整数将四舍五入到小数点左侧的位置
"""
c = np.array([1.0,5.55,  123,  0.567,  25.532])
print(f"原数组：{c}")
print(f"舍入后：{np.around(c)}")
print(f"舍入后保留一位小数：{np.around(c, decimals = 1)}")
print (f"舍入到小数点左侧位置：{np.around(c, decimals =  -1)}")
"""
decimals=1 → 保留 1 位小数

decimals=0 → 保留到个位

decimals=-1 → 舍入到十位

decimals=-2 → 舍入到百位
"""

print("---------------------------------------------------------------")
#numpy.floor() 返回小于或者等于指定表达式的最大整数，即向下取整
d = np.array([-1.7,  1.5,  -0.2,  0.6,  10])
print(f"原数组：{d}")
print(f"向下取整的数组：{np.floor(d)}")
#numpy.ceil() 返回大于或者等于指定表达式的最小整数，即向上取整。
print(f"向上取整的数组：{np.ceil(d)}")