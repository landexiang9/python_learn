# 在____________上补充代码 （12根短线）
#请在.....处填写多行表达式或语句
#可以修改其他代码

#
# 在……上补充一行或多行代码 （6个点）
#
import jieba
dela = '-;:,.()"<>'
s = input("请输入一句话:")
print("\n这句话是:{}".format(s))
s1=''
for i in s:
    if i in dela:
        continue
    else:
        s1=s1+i
ci=jieba.lcut(s1)
print("替换之后是:{}".format(s1))
print("里面有 {}个词语。".format(len(ci)))


