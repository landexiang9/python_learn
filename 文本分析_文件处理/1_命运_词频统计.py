# 以下代码为提示框架
# 请在...处使用一行或多行代码替换
# 请在______处使用一行代码替换
#
# 注意：提示框架代码可以任意修改，以完成程序功能为准

txt=open("命运.txt",'r')
data=txt.read()
test=open('test.txt','w+')
d={}
for i in data:
    if i not in"，。“”：？！‘’\n":
        d[i]=d.get(i,0)+1
ls=list(d.items())
ls.sort(key=lambda x:x[1],reverse=True)
c=str(ls[0][0])+':'+str(ls[0][1])

print(c)

#d = {}
#...
#print("{}:{}".format(______))
