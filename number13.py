#numpy.char.add() 函数依次对两个数组的元素进行字符串连接。
import numpy as np
print(f"连接两个字符串：{np.char.add(["hello "], ["world"])}")

print("----------------------------------------------------------------")
#numpy.char.multiply() 函数执行多重连接。
print(f"多重连接：{np.char.multiply(["hello "], 3)}")

print("------------------------------------------------------------------")
# numpy.char.center() 函数用于将字符串居中，并使用指定字符在左侧和右侧进行填充。
#np.char.center(str , width,fillchar) ：
print(f"将yujie居中：{np.char.center("yujie", 20, "*")}")

print("------------------------------------------------------------------------------")
#numpy.char.capitalize() 函数将字符串的第一个字母转换为大写：
print(f"将第一个字母转为大写：{np.char.capitalize("yujie")}")

print("------------------------------------------------------------------------------------")
#numpy.char.title() 函数将字符串的每个单词的第一个字母转换为大写
print(f"将字符串中每个单词的第一个字母转为大写：{np.char.title("hello world")}")

print("-----------------------------------------------------------------------------------------")
#numpy.char.lower() 函数对数组的每个元素转换为小写。它对每个元素调用 str.lower。
print(f"将每个元素转为小写：{np.char.lower("HELLO WORLD")}")

print("-------------------------------------------------------------------------------------------")
#numpy.char.upper() 函数对数组的每个元素转换为大写。它对每个元素调用 str.upper
print(f"将每个元素转为大写：{np.char.upper(["hello", "world"])}")

print("-------------------------------------------------------------------------------------------")
#numpy.char.split() 通过指定分隔符对字符串进行分割，并返回数组。默认情况下，分隔符为空格。
print(f"按空格分割字符串：{np.char.split("I love you")}") #['I', 'love', 'you']
print(f"按.分割：{np.char.split("I.love.you", sep = ".")}") # ['I', 'love', 'you']

print("----------------------------------------------------------------------------------------------")
#numpy.char.splitlines() 函数以换行符作为分隔符来分割字符串，并返回数组。
print(f"换行符分割：{np.char.splitlines("I\nlove\nyou")}")  #['I', 'love', 'you']
print(f"换行符分割：{np.char.splitlines("I\rlove\ryou")}")  #['I', 'love', 'you']

print("------------------------------------------------------------------------------------------------")
#numpy.char.strip() 函数用于移除开头或结尾处的特定字符。

#移除字符串头尾的a
print(f"移除字符串头尾的a：{np.char.strip("abbbaca", "a")}")
#移除数组元素头尾的a
print(f"移除数组元素头尾的a:{np.char.strip(["abca", "ayua", "jiea"], "a")}")

print("-------------------------------------------------------------------------------------------------")
#numpy.char.join() 函数通过指定分隔符来连接数组中的元素或字符串
print(f"使用:来连接字符串：{np.char.join(":", "goodluck")}")  #使用:来连接字符串：g:o:o:d:l:u:c:k

print(f"指定多个分割符来操作数组元素：{np.char.join([":","-"], [ "good", "luck"])}")  #指定多个分割符来操作数组元素：['g:o:o:d' 'l-u-c-k']

print("----------------------------------------------------------------------------------------------------")
#numpy.char.replace() 函数使用新字符串替换字符串中的所有子字符串。
print(f"替换：{np.char.replace("you are dao mei", "dao mei", "good luck")}") #替换：you are good luck

print("-------------------------------------------------------------------------------------------------------------------")
#numpy.char.encode() 函数对数组中的每个元素调用 str.encode 函数。 默认编码是 utf-8，可以使用标准 Python 库中的编解码器。
print(f"将goodluck编码：{np.char.encode("goodluck", "cp500")}")
#numpy.char.decode() 函数对编码的元素进行 str.decode() 解码。
a = np.char.encode("goodluck", "cp500")
print(f"将goodluck解码：{np.char.decode(a,"cp500")}")