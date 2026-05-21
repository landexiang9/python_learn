# 
# 以下代码仅供参考。
# 

import jieba
f=open('clean.txt','r',encoding='utf-8')
txt=f.read()
lcut=jieba.cut(txt)
d = {}
for i in lcut:
    if len(i) >=3:
        d[i]=d.get(i,0)+1

lt = list(d.items())
lt1=[]
lt.sort(key = lambda x:x[1],reverse = True)
for i in range(10):
    lt1.append(str(lt[i][0]+':'+str(lt[i][1])))
txtout=','.join(lt1)
print(txtout)
                                            
    
