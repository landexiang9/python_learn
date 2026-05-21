#
# 在……上补充一行或多行代码
# 可修改其他代码

#第一问：统计素材文件中学生人数


f1=open('data301.txt','rt')
stu_lst=f1.readlines()
count=len(stu_lst)
print(f"素材文件中学生的人数是{count}")


#第二问：计算所有学生的平均分

stu_dic={}
all_sc=0
for stu_str in stu_lst:
    if '\n' in stu_str:
        stu_str=stu_str.replace('\n','')
    
    stu=stu_str.split(':')
    name=stu[0]
    score=stu[1].split(',')[1]
    all_sc=all_sc+int(score)
    stu_dic[name]=int(score)
print(count,len(stu_dic))
avg=all_sc/len(stu_dic)
print(all_sc/count)
print(f"所有学生的平均分是{avg:.1f}")


##avg=sum([int(score) for score in stu_dic.values()])/len(stu_dic)
##
##……

#第三问：输出学生分数信息到result文件中

name_score=list(stu_dic.items())

name_score.sort(key=lambda x :x[1],reverse=True)

name_score_lst=[str(item[0])+","+str(item[1])+"\n" for item in name_score]
f2=open('result301.txt','wt')
f2.writelines(name_score_lst)
f2.close()
