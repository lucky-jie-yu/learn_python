# 计算几天前并转换为指定格式。
import time
import datetime
#先获得时间数组格式的日期
threeDayAgo = datetime.datetime.now() - datetime.timedelta(days=3)
#转为时间戳
timeStamp = int(time.mktime(threeDayAgo.timetuple()))
print(f"时间戳为：{timeStamp}")
#转成其他字符串格式
otherStyleTime = threeDayAgo.strftime("%Y-%m-%d %H:%M:%S")
othreStyleTIme2 = time.strftime("%Y-%m-%d %H:%M:%S", threeDayAgo.timetuple())
print(f"其他格式的日期是：{otherStyleTime}\n{othreStyleTIme2}")
