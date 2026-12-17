"""
简单的赋值不会创建数组对象的副本。 相反，它使用原始数组的相同id()来访问它。 id()返回 Python 对象的通用标识符，类似于 C 中的指针。
"""
import numpy as np
a = np.arange(6)
print(f"a:{a}")
print(f"调用id()函数：{id(a)}")
print("a赋值给b:")
b = a
print(f"b和a有相同的id, b:{id(b)}")
print("修改b的形状")
b.shape = 3, 2
print(b)
print(f"a的形状也修改了：{a}")


print("------------------------------------------------")
#ndarray.view() 方法会创建一个新的数组对象，该方法创建的新数组的维数变化不会改变原始数据的维数。
a2 = np.arange(6).reshape(3, 2)
print(f"a:{a}")
b = a.view()
print(f"创建a的视图：{b}")
print(f"两个数组的id不同，a:{id(a)}, b:{id(b)}")
#修改b的形状，并不会修改a的形状
b.shape = 2, 3
print(f"a:{a}")
print(f"b:{b}")

print("-------------------------------------------------------------")
#使用切片创建视图修改数据会影响到原始数组
a3 = np.arange(12)
print(f"a3:{a3}")
#创建切片
b3 = a3[3:]
c3 = a3[3:]
b3[1]=123
c3[2]=234
print(a3)
print(id(a),id(b),id(a3[3:]))

print("----------------------------------------------------------------")
a4 = np.array([[10,10],  [2,3],  [4,5]])
print(f"a4:{a4}")
b4 = a4.copy()
print(f"b4:{b4}")
#b与a不共享内容
print(b4 is a4)
#修改b的内容
b4[0, 0] = 100
print(f"修改后的b4:{b4}")
print(f"a4保持不变:{a4}")