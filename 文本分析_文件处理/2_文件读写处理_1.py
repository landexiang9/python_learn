# 以下代码为提示框架
# 请在...处使用一行或多行代码替换
# 请在______处使用一行代码替换
#
# 注意：提示框架代码可以任意修改，以完成程序功能为准

file=open('earpa001.txt','r',encoding='utf-8')
fo=open('earpa001_count.txt','w+',encoding='utf-8')
d = {}
for line in file:
    t=line.split( )
    t1=t[2]
    t2=t1.split(',')
    t3=t2[1]+','+t2[2]
    d[t3]=d.get(t3,0)+1

ls = list(d.items())
ls.sort(key=lambda x:x[1], reverse=True) # 该语句用于排序
for i in range(len(ls)):
    a=ls[i]
    a1=str(a[0].replace(',','-'))+','+str(a[1])+'\n'
    fo.write(a1)
    
'''
fo.write('{},{}\n'.format(ls[0],ls[1]))
'''
fo.close()
file.close()
