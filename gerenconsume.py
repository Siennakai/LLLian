# 个人消费计算器
print("个人消费计算器")
q = float(input("请输入今天收入："))
w = float(input("请输入午餐花费"))
e = float(input("请输入晚餐花费"))
r = float(input("请输入其他消费"))
total = w + e + r  # total=sum([w,e,r])
todayre = q - total
if todayre >= 100:
    print("今天控制的不错！")
elif todayre < 0:
    print("今天超支了")
elif todayre < 100:
    print("今天花的有点多")
