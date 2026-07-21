import time

we00 = [13, 63, 16, 19, 4]

# 最大值、最小值、平均值
max_num = max(we00)
min_num = min(we00)
avg_num = sum(we00) / len(we00)
print("最大值：", max_num)
print("最小值：", min_num)
print(f"平均值：{avg_num:.2f}")

# 筛选大于15的数字
print("大于15的数据：")
for n in we00:
    if n > 15:
        print(n)

# 10秒倒计时
for t in range(10, -1, -1):
    print(t)
    time.sleep(1)
print("程序运行完毕")
