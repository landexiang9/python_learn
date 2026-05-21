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
st18="2018:"
stl18=[]
for i in range(10):
    stl18.append(str(lt18[i][0])+':'+str(lt18[i][1]))
st181=','.join(stl18)
st18=st18+st181

st19="2019:"
stl19=[]
for i in range(10):
    stl19.append(str(lt19[i][0])+':'+str(lt19[i][1]))
st191=','.join(stl19)
st19=st19+st191
print(st19)
print(st18)