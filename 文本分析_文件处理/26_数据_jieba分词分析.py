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
##a=0
##b=0
##c=0
##d=0
for w in words:
    ds[len(w)]=ds.get(len(w),0)+1
##    if len(w)==2:
##        a=a+1
##    elif len(w)==3:
##        b=b+1
##    elif len(w) ==4:
for i in range(2,6):
    print('{}字词有{}个'.format(i,ds[i]))
ds2={}
ds3={}
ds4={}
ds5={}
for i in words:
    
    if len(i)==2:
        ds2[i]=ds2.get(i,0)+1
    elif len(i)==3:
        ds3[i]=ds3.get(i,0)+1
    elif len(i) ==4:
        ds4[i]=ds4.get(i,0)+1
    elif len(i) ==5:
        ds5[i]=ds5.get(i,0)+1
ls2=list(ds2.items())
ls3=list(ds3.items())
ls4=list(ds4.items())
ls5=list(ds5.items())

ls2.sort(key=lambda x:x[1],reverse=True)
ls3.sort(key=lambda x:x[1],reverse=True)
ls4.sort(key=lambda x:x[1],reverse=True)
ls5.sort(key=lambda x:x[1],reverse=True)
print(ls2[0][0])
print(ls3[0][0])
print(ls4[0][0])
print(ls5[0][0])

    
