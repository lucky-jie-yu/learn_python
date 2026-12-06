#移除字典中的某个键值对，del,pop,items()
my_dict = {"a" :25 , "b" : 23, "c": 20}
print(f"移除前字典：{my_dict}")
del my_dict["b"] #删除不存在的键会报错
print(f"移除后字典：{my_dict}")
#使用pop移除，删除不存在的键不会报错，可以自定义提示
removed_value = my_dict.pop("b","没有该键（key)")
print(f"移除后的字典:{my_dict}, 移除的值：{removed_value}")
#使用items()移除
new_dict = {key : value for key, value in my_dict.items() if key != "c"}
print(f"移除后的字典:{new_dict}")

