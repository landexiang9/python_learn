# 以下代码为提示框架
# 请在...处使用一行或多行代码替换
#
# 注意：提示框架代码可以任意修改，以完成程序功能为准

txt=open("命运.txt",'r')
txt1=open("命运-频次排序.txt",'w+',encoding='utf-8')
t=txt.read()

d = {}
s=""
for i in t:
    if i not in ' \n，。：《》“”':
        d[i]=d.get(i,0)+1
ls = list(d.items())
ls.sort(key=lambda x:x[1], reverse=True)

for c in range(len(ls)):
    a=str(ls[c][0])+':'+str(ls[c][1])+','
    
    s=s+a


txt1.write(s[:-1])

txt.close()
txt1.close()


