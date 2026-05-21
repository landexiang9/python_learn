#
# 在____________上补充代码
# 在……上补充一行或多行代码
# 可以修改其他代码
#



fs = open("score202.txt","r",encoding='utf-8')
ls = fs.readline().split(';')
fb = open("base202.txt","r",encoding='utf-8')
lb = fb.readline().split(';')
fo = open("stud202.txt","w")
ds = {}
db = {}
for l in ls:
    if l not in '\n':
        t=l.split(',')
        
        ds[t[0]]=str(t[1])+','+str(t[2])
for l in lb:
    if l not in '\n':
        t=l.split(',')
        db[t[0]]=str(t[1])
for  i in ds:
    ds[i]=ds.get(i)+','+db.get(i)
lst=list(ds.items())
for i in lst:
    fo.writelines(i[0]+','+i[1]+';')


fs.close()
fb.close()
fo.close()
