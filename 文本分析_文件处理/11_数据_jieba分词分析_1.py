# 
# 以下代码仅供参考。
# 

import jieba
f18=open('data2018.txt','r')
f19=open('data2019.txt','r')
txt18=f18.read()
txt19=f19.read()
cut18=jieba.lcut(txt18)
cut19=jieba.lcut(txt19)
d18 = {}
d19={}
for i in cut18 :
    if i not in "，。、\n “”" and len(i)>=2:
        d18[i]=d18.get(i,0)+1
lt18 = list(d18.items())
lt18.sort(key = lambda x:x[1],reverse = True)

for i in cut19:
    if i not in "，。、\n “”" and len(i)>=2:
        d19[i]=d19.get(i,0)+1
lt19 = list(d19.items())
lt19.sort(key = lambda x:x[1],reverse = True)

stl18=[]
for i in range(10):
    stl18.append(str(lt18[i][0]))


stl19=[]
for i in range(10):
    stl19.append(str(lt19[i][0]))


same=set()
only18=[]
only19=[]
for i in stl18:
    if i in stl19:
        same.add(i)
    else:
        only18.append(i)
        
for i in stl19:
    if i in stl18:
        same.add(i)
    else:
        only19.append(i)
st18='2018特有:'
st181=','.join(only18)
st19='2019特有:'
st191=','.join(only19)
sam='共有词语:'
sam1=','.join(same)
sam=sam+sam1
st18=st18+st181
st19=st19+st191
print(sam)
print(st19)
print(st18)

