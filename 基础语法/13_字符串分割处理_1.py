# 以下代码为提示框架
# 请在...处使用一行或多行代码替换
# 请在______处使用一行代码替换
#
# 注意：提示框架代码可以任意修改，以完成程序功能为准

f = open('data.txt', 'r',encoding="utf-8")
d={}
d2={}
ls2=[]
for line in f:
    line=line.replace('\n','')
    if line not in ['']:
        ls=line.split(',')
        d[ls[2]]=d.get(ls[2],0)+1
        d2[ls[2]]=d2.get(ls[2],'')+' '+str(ls[1])
lt1=list(d.items())
lt2=list(d2.items())
for d in range(len(lt1)):
##    print(lt1[d][0]+":"+str(lt1[d][1]))+lt2[d][1][1:]
    print('{:>4}: {:>4} : {}'.format(lt1[d][0],lt1[d][1],lt2[d][1][1:]))

    
    

##for d in unis:
##    print('{:>4}: {:>4} : {}'.format(____________)
