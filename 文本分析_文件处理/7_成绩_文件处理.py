# 请在...处使用多行代码替换
#
# 注意：其他已给出代码仅作为提示，可以修改
sco=open('score.txt','r')
txt=sco.readlines()
l2=[]
for i in txt:
    i.replace('\n','')
    l=i.split()
    count=int(l[2])+int(l[3])+int(l[4])+int(l[5])+int(l[6])+int(l[7])+int(l[8])+int(l[9])+int(l[10])+int(l[11])
    l.append(count)
    l2.append(l)
l2.sort(key=lambda x:x[-1],reverse=True)
file=open('candidate0.txt','w')
for t in l2[:10]:
    t1=' '.join(t[:-1])+'\n'
    file.write(t1)
file.close()
      



##L=[]                          #L中的元素是学生原始成绩和总成绩
##
##...  #此处可多行
##
##L.sort(key=lambda x:x[-1],reverse=True)   #按学生总成绩从大到小排序
##
##...  #此处可多行


    
