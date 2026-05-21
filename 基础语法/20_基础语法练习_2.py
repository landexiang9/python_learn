#
# 在……上补充一行或多行代码，不得修改其他代码
#

import random as r
r.seed(0)
persons = ['Alice', 'Bob','lala', 'baicai']
flag = 3
while flag>0:
    flag -= 1
    name=input()
    if name in persons:
        num=r.randint(1000,9999)
        print('{} {}'.format(name, num))
    elif name == 'q':
        break
    else:
        print('对不起，您输入的名字不存在。')
    

