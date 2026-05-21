# 请在...处使用多行代码替换
#
# 注意：其他已给出代码仅作为提示，可以修改

import jieba
f1= open('data.txt','r')
txt=f1.read()
l=jieba.lcut(txt)
d = {}
for i in l:
    if len(i)>2:
        d[i]=d.get(i,0)+1
ls = list(d.items())
ls.sort(key=lambda x:x[1], reverse=True) # 此行可以按照词频由高到低排序
out=open('out2.txt','w')
for t in ls:
    w=str(t[0])+':'+str(t[1])+'\n'
    out.write(w)
out.close()




