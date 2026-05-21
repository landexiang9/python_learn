# 以下代码为提示框架
# 请在...处使用一行或多行代码替换
# 请在______处使用一行代码替换
#
# 注意：提示框架代码可以任意修改，以完成程序功能为准

data = input()  # 姓名 年龄 性别
ls=data.split( )
name=ls[0]
sex=ls[1]
age=int(ls[2])
allage=0
man=0
n=0
while data:
    ls=data.split( )
    name=ls[0]
    sex=ls[1]
    age=int(ls[2])
    allage=allage+age
    n=n+1
    if sex=="男":
        man=man+1
    data = input()
avag=allage/n
print("平均年龄是{:.2f} 男性人数是{}".format(avag,man))
