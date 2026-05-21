# 在____________上补充代码
# 在……上补充一行或多行代码
#


a, i = 0, 0
ss = input("请输入字符串：")
fir=[]
for t in ss:
    if t in "abcdefghijklmnopqrstuvwxyz":
        i=i+1
    else:
        fir.append(t)
        
if i < len(ss):
    print("不全是英文字母", fir[0])
else:
    print("全部都是英文字母")
