#
# 在____________上补充代码
# 在……上补充一行或多行代码
#



import jieba

fs = open("八十天环游地球.txt", "r")
lss = fs.readlines()
fs.close()

dels=' "？！：，。'

lens =0
for lr in lss:
    if lr:
        lens=lens+1
print("共{}个非空行".format(lens))

alens =0
wlens =0
wle=set()
for lr in lss:
    
    for i in lr:
        if i in dels:
            lr=lr.replace(i,'')
    
            
    wl=jieba.lcut(lr)
    
    alens=alens+len(lr)
    
    for i in wl:
        wle.add(i)
    
wlens=len(wle)        
print("剩余字符数{}, 词语数{}".format(alens, wlens))

fo=open('八十天环游地球-章节.txt','w') 
for lr in lss:
    if (lr[0]=='第' and lr[2]=='章')or(lr[0]=='第' and lr[3]=='章')or(lr[0]=='第' and lr[4]=='章'):
        fo.writelines(lr)
    
    
fo.close()
