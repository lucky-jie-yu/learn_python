"""
Python 按字母顺序对列表排序，可以使用以下两个方法：

sort() 方法 -- 即直接修改原始列表，不创建新的排序副本，该方法会改变原列表的顺序，不返回新的排序列表。
sorted() 函数 -- 创建一个新的已排序列表，不修改原始列表，该函数返回一个新的已排序列表，原列表保持不变。
"""
my_list = ["apple", "cherry", "banaba", "date"]
my_list.sort() #按字母顺序排序
print(f"my_list本身被修改了:{my_list}")

print("------------------------------------------------")
my_list2 = ["date", "cherry", "banaba", "apple"]
new_list = sorted(my_list2)
print(f"my_list2：{my_list2}")
print(f"new_list:{new_list}")

print("----------------------------------------------------")
"""
如果你希望按字母顺序的反向顺序排序（降序），可以在 sort() 方法或 sorted() 函数中传递 reverse=True 参数。
"""
my_list3 = ["c", "a", "b", "d"]
new_list2 = sorted(my_list3, reverse = True)
my_list3.sort(reverse = True)
print(f"逆序：{new_list2}")
print(f"修改原数组的逆序：{my_list3}")