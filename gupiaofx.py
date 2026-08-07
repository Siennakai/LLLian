# 股票/btc分析器
q = float(input("昨天价格："))
w = float(input("今天价格："))
eva = w - q
rate = eva / q
print("价格变化：", eva)
print("涨跌幅：", rate)
if rate > 0:
    print("上涨")
elif rate == 0:
    print("不涨不跌")
else:
    print("下跌")
