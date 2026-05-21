#PY301-1.py
#请在.....处填写多行表达式或语句
#可以修改其他代码

def ravg(lst):
    sum=0
    for i in lst:
        sum+=eval(i)
    return round(sum/len(lst),1)

qzlst=[]
swlst=[]
zylst=[]
with open("data_yiqing.csv","r") as f:
    txt=f.readlines()
    for i in range(5):
        print(txt[i])
for i in range(len(txt)):
    if   not i == 0:
        lt=txt[i].split(',')
        qzlst.append(lt[1])
        swlst.append(lt[2])
        zylst.append(lt[3])


avglst=["平均值",str(ravg(qzlst)),str(ravg(swlst)),str(ravg(zylst))]
maxlst=["最大值",str(max(qzlst)),str(max(swlst)),str(max(zylst))]
minlst=["最小值",str(min(qzlst)),str(min(swlst)),str(min(zylst))]

with open("tongji.csv","w") as f:
    f.writelines('统计,确诊,死亡,治愈'+"\n")
    f.writelines(','.join(avglst)+"\n")
    f.writelines(','.join(maxlst))
    f.writelines(','.join(minlst))
