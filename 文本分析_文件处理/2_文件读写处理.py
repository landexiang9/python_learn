# 以下代码为提示框架
# 请在...处使用一行或多行代码替换
# 请在______处使用一行代码替换
#
# 注意：提示框架代码可以任意修改，以完成程序功能为准

file=open('sensor.txt','r',encoding='utf-8')
file2=open('earpa001.txt','w+',encoding='utf-8')
for line in file:
    ls=line.split( )
    t=ls[2]
    t2=t.split(',')
    if t2[0]=='earpa001':
       file2.write(ls[0]+' '+ls[1]+' '+ls[2]+'\n')
file.close()
file2.close()
        

   #fo.write('{},{},{},{}\n'.format(______))
