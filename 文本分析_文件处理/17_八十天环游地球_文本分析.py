#
# 在____________上补充代码
# 在……上补充一行或多行代码
# 可修改其他代码

import jieba

fs = open("data301.txt", "r")
lss = fs.readlines()
fs.close()

lens =0
for lr in lss:
    if  not lr=='\n': 
        lens=lens+1
print("共{}个非空行。".format(lens))

ts = {}
for lr in lss:
    if ':' in lr:
        t=lr.index(':')
        ts[lr[:t]]=''

names = ts.keys()

print("共{}个人发言：{}".format(len(ts),",".join(names)))

for r in ts.keys():
    for lr in lss:
        if ':' in lr:
            t=lr.index(':')
            if lr[:t]==r:
                ts[lr[:t]]=str(ts.get(lr[:t],''))+lr[t+1:]
                
ls=list(ts.items())
for i in ls:
    word=jieba.lcut(i[1])
    di={}
    for i in word:
        di[i]=di.get(i,0)+1
        ls1=list(di.items())
        ls1.sort(key=lambda x :x[1])
        print("{}说了{}个词，最多的词是：{}".format())
