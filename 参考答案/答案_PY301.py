#
# 在____________上补充代码
# 在……上补充一行或多行代码
# 可以修改其他代码
#

import jieba
fs = open("data301.txt","r")
lss = fs.read()
fs.close()

for c in "，。？！：":
    print('"{}"的个数为{}个'.format(c,lss.count(c)))

ds = {}
words=jieba.lcut(lss)
for w in words:
    if len(w)>=2:
        ds[len(w)]=ds.get(len(w),[])+[w]
for i in range(2,6):
    print('{}字词有{}个'.format(i,len(ds[i])))


for s in range(2,6):
    dc={}
    for m in ds[s]:
        dc[m]=dc.get(m,0)+1
    ls=list(dc.items())
    ls.sort(key=lambda x:x[1],reverse=True)
    print(ls[0][0])
    
