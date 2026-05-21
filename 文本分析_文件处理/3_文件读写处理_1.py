# 以下代码为提示框架
# 请在...处使用一行或多行代码替换
# 请在______处使用一行代码替换
#
# 注意：提示框架代码可以任意修改，以完成程序功能为准


fi = open("论语.txt", 'r',encoding="gbk")
fo = open("论语-原文.txt", 'w+',encoding="utf-8")
t=''
for line in fi:
    if "“" in line and "(" not in line[0:3]:
          t=t+line
t=t.replace('【原文】','')    

fo.writelines(t)
