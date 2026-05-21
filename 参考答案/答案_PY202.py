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
    data=l.split(',')
    if len(data)>=2:
        ds[data[0]]=data[1:]
for l in lb:
    data=l.split(',')
    if len(data)>=2:
        ds[data[0]]+=[data[1]]
ll=list(ds.items())
for i in ll:
    fo.write('{},{};'.format(i[0],','.join(i[1])))


fs.close()
fb.close()
fo.close()
