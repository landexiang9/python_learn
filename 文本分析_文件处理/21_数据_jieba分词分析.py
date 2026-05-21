#
# 在……上补充一行或多行代码
#
import jieba
f=open('data2.txt','w',encoding='utf-8')
s = input("请输入一个中文字符串，包含逗号和句号：")
k=jieba.lcut(s)
d1 = {}
for i in k:
    if  len(i)>=2:
        d1[i]=d1.get(i,0)+1
dl1=list(d1.items())
for i in dl1:
    st=i[0]+':'+str(i[1])+'\n'
    f.writelines(st)
f.close()
    
    
