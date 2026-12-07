#将字符串时间转为时间戳
import time
t1 = "2026-12-07 11:13:00"

#先转化为时间数组
time_array = time.strptime(t1, "%Y-%m-%d %H:%M:%S")#需要与t1的格式严格匹配
#转为时间戳
time_stamp = int(time.mktime(time_array))
print(f"时间戳为：{time_stamp}")

#格式转换，转为 /
t2 = "2026/12/7 11:23:00"
#先转为时间数组，再转为其他格式
timeArray = time.strptime(t2, "%Y/%m/%d %H:%M:%S")
otherStyleTime = time.strftime("%Y/%m/%d %H:%M:%S", timeArray)
print(f"其他格式的时间：{otherStyleTime}")