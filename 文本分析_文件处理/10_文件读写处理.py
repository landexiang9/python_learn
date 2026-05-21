# 请在______处使用一行或多行代码替换
#
# 注意：其他已给出代码仅作为提示，可以修改


num1=0
num2=0

f = open("univ.txt", "r")

l=f.readlines()
for i in l:
    if ('大学' in i or '学院' in i) and '学生' not in i:
        print(i)
        if '大学' in i:
            num1=num1+1
        elif '学院' in i:
            num2=num2+1
        
        

f.close()

print("包含大学的名称数量是{}".format(num1))
print('包含学院的名称数量是{}'.format(num2))
