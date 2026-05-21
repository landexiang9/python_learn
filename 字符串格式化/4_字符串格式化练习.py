# 以下代码为提示框架
# 请在...处使用一行或多行代码替换
# 请在______处使用一行代码替换
#
# 注意：提示框架代码可以任意修改，以完成程序功能为准


data = input()  # 课程名 考分
ls=[]
n=0
while data:
    ls1=data.split()
    ls.append([ls1[0],int(ls1[1])])
    n=n+1
    data = input()
a=0
for t in ls:
    a=a+t[1]
avg=a/n
    
ls.sort(key=lambda x :x[1])
print(ls)
print("最高分课程是{} {}, 最低分课程是{} {}, 平均分是{:.2f}".format(ls[-1][0],ls[-1][1],ls[0][0],ls[0][1],avg))
