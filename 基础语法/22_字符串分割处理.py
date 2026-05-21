# 请在......处完善代码，可以修改其他代码

import random as r
r.seed(1)
s=input("请输入三个整数 n,m,k：")
slist=s.split(",")
for i in range(int(slist[0])):
    t=r.randint(int(slist[2]),int(slist[1]))
    print(t,end='\n')



