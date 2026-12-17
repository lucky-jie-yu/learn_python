#numpy 排序，条件筛选函数
import numpy as np
#numpy.sort() 函数返回输入数组的排序副本,格式：numpy.sort(a, axis, kind, order)
a1 = np.array([[3,7],[9,1]])
print(f"原数组：{a1}")
print(f"调用sort函数之后：{np.sort(a1)}") #默认按行排序
#按列排序
print(f"调用sort后：{np.sort(a1, axis = 0)}")

#在sort函数中排序字段
dt = np.dtype([("name", "S10"), ("age", int)])
a2 = np.array([("b", 15), ("a", 10), ("d", 25), ("c", 20)], dtype=dt)
print(f"原数组是：{a2}")
print(f"按name字段排序后的数组是：{np.sort(a2, order = "name")}")
print(f"按age排序：{np.sort(a2, order = "age")}")

print("-------------------------------------------------------------------------------------")
#numpy.argsort() 函数返回的是数组值从小到大的索引值。
a3 = np.array([3, 1, 2])
print(f"原数组是：{a3}")
print(f"返回数组升序的索引值：{np.argsort(a3)}")
print(f"以排序后的顺序重构原数组：{a3[np.argsort(a3)]}")
print('使用循环重构原数组：')
for index in np.argsort(a3):
    print(a3[index], end=" ")

print("------------------------------------------------------------------------------------------")
#numpy.lexsort 的间接排序：它不直接返回排好序的数据，而是返回一个索引数组，告诉你按什么顺序去取原数据
nm =  ('raju','anil','ravi','amar')
dv =  ('f.y.',  's.y.',  's.y.',  'f.y.')
ind = np.lexsort((dv, nm))
print(f"索引数组是：{ind}")
print ('使用这个索引来获取排序后的数据：')
print([nm[i] + "," + dv[i] for i in ind])


print("-------------------------------------------------------------------------------------------")
#numpy.argmax() 和 numpy.argmin()函数分别沿给定轴返回最大和最小元素的索引
a4 = np.array([[30,40,70],[80,20,10],[50,90,60]])
print(f"a4 = {a4}")
print(f"0轴最大值：{np.argmax(a4, axis = 0)}")
print(f"1轴最大值：{np.argmax(a4, axis = 1)}")
_min = np.argmin(a4, axis = 0)
print(f"展平后的数组最小值：{a4.flatten()[_min]}")

print("-----------------------------------------------------------------------------------------------")
#numpy.nonzero() 函数返回输入数组中非零元素的索引
a5 = np.array([[30,40,0],[0,20,10],[50,0,60]])
print(f"a5非零元素的索引：{np.nonzero(a5)}")


print("------------------------------------------------------------------------------------------------")
#numpy.where() 函数返回输入数组中满足给定条件的元素的索引
a6 = np.arange(9.).reshape(3,3)
print(f"原数组是：{a6}")
print(f"大于3的元素索引：{np.where(a6 > 3)}")

print("----------------------------------------------------------------------------------------------")
#numpy.extract() 函数根据某个条件从数组中抽取元素，返回满条件的元素。
a7 = np.arange(9.).reshape(3,3)
print(f"原数组是：{a7}")
#定义条件，选择偶数元素
condition = np.mod(a7, 2) == 0
print(f"按元素的条件值：{condition}")
print(f"偶数是：{np.extract(condition, a7)}")
