#在 _____上补充一行代码
#不要修改其他代码

import random
random.seed(20)
sum=0
for i in range(10):
    n=random.randint(1,20)
    sum+=n
    print(f'第{i}个数:{n}')
print("10个随机数的平均数是:{}".format(round(sum/10,1)))

