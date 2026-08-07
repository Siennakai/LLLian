# 文件整理小工具
list1 = ["照片.jpg", "报告.pdf", "音乐.mp3", "课程.pdf", "截图.png", "电影.mp4"]
for q in list1:
    if q == "照片.jpg" and "截图.png":
        print("图片：", list1[0], list1[4])
    if q == "报告.pdf" and "课程.pdf":
        print("PDF:", list1[1], list1[3])
    if q == "音乐.mp3":
        print("音频：", list1[2])
    if q == "电影.mp4":
        print("视频：", list1[5])
print("运行结束！")
#注意这个有点问题得分4
