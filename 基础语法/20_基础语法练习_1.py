#
# 编写代码替换横线
#

s = input("请输入5个小写字母：")
ls=[]
for i in s:
    ls.append(chr(ord(i)-32))
print(','.join(ls))
