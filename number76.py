#删除字符串首尾空格，删除字符串首尾的空格可以使用 strip() 方法
original_string = "   这是一个带有空格的字符串   "
stripped_string = original_string.strip()
print(f"原字符串：{original_string}")
print(f"删除空格后的字符串：{stripped_string}")


print("---------------------------------------------------------")
#如果字符串中有 \n 等字符，并且只想删除空格，则需要在 strip() 方法上显式指定它
my_string = "   \tpython   "
result_string = my_string.strip(" ")
print(f"my_string: {my_string}")
print(f"result_string: {result_string}")


print("------------------------------------------------------------")
import re
#也可以使用正则表达式来删除字符串首尾的空格
my_string2 = "   python   "
result_string2 = re.sub(r'^\s+|\s+$', "", my_string2)
print(f"my_string2:{my_string2}")
print(f"result_string2:{result_string2}")


print("------------------------------------------------------------------")
"""
另外 Python 还提供了两个方法用于删除字符串首尾的空格：

lstrip() -- 删除字符串开头的空格。
rstrip() -- 删除字符串结尾的空格。
"""
my_string3 = "   python      "
front_string3 = my_string3.lstrip(" ")
rear_string3 = my_string3.rstrip(" ")
print(f"my_string3:{my_string3}")
print(f"rear_string3:{rear_string3}")
print(f"front_string3:{front_string3}")