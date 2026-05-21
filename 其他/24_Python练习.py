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
  ……


avglst=["平均值",ravg(qzlst),ravg(swlst),ravg(zylst)]
maxlst=["最大值",max(qzlst),max(swlst),max(zylst)]
minlst=["最小值",min(qzlst),min(swlst),min(zylst)]

with open("tongji.csv","w") as f:
    ……
