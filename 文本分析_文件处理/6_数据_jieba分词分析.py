# 请在...处使用多行代码替换
#
# 注意：其他已给出代码仅作为提示，可以修改
import jieba
f1= open('data.txt','r')
txt=f1.read()
l=jieba.lcut(txt)

f = open('out1.txt','w')
j=set(l)

   
for t in j:
    if len(t)>=3:
        f.writelines(t+'\n')
    
f.close()
