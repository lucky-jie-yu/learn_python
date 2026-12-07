#给定一个时间戳，将其转换为指定格式的时间
import time
#获得当前时间戳
now = int(time.time())
#转换成其他日期格式
timeArray = time.localtime(now)#先转时间数组
otherStyleTime = time.strftime("%Y-%m-%d %H:%M:%S", timeArray)
print(otherStyleTime)