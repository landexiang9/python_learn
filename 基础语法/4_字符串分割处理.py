# 以下代码为提示框架
# 请在...处使用一行或多行代码替换
# 请在______处使用一行代码替换
#
# 注意：提示框架代码可以任意修改，以完成程序功能为准

file=open('PY301-SunSign.csv','r',encoding='gbk')
ls = []
for i in file:
    ls.append(i.split(','))
st=input('请输入你的星座中文名称(例如,双子座):')
for t in ls:
    if st == t[1]:
         print("{}的生日位于{}-{}之间".format(st,t[2],t[3]))


