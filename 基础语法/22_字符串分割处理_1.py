#
# 在____________上补充代码
# 在……上补充一行或多行代码
#


fi = open("data301.txt","r")
dc = {}
name = ''
count = 0
flag = 1
for line in fi:
    if '"name":' in line:
        name = line.split(':')[1].strip(' ,"\n')
        flag = 1
    elif '"value":' in line and flag == 1:
        dx = int(line.split(':')[1].strip(' \n'))
        dc[name] = dx
        flag = 0
        count=count+1
fi.close()
print("一共有{}个地区".format(count))

ls=list(dc.items())
ls.sort(key=lambda x:x[1],reverse=True)
print("确诊人数最多的地区是{}，人数是{}".format(ls[0][0],ls[0][1]))

lw = 0
lz = 0
for i in ls:
    if i[1]>10000:
        lw=lw+1
    elif i[1]==0:
        lz=lz+1
print("确诊人数超过1W的地区有{}个".format(lw))
print("确诊人数为0的地区有{}个".format(lz))
