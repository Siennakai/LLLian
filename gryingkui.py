# 个人盈亏计算器
print("个人盈亏计算器开始运行！")
q = float(input("请输入买入价格："))
w = float(input("请输入卖出价格："))
e = float(input("请输入买入数量："))
msum = e*q
mmsum = w*e
spread = mmsum - msum
rate = spread / msum
if spread > 0:
    print("盈利了：", rate)
    if rate > 0.1:
        print("表现不错！")
elif spread == 0:
    print("不亏不赚")
else:
    print("亏损了:", rate)
    if rate < 0.05:
        print("需要注意风险！")
print("计算结束！")
