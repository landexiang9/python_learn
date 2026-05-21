# 请在______处使用一行或多行代码替换
#
# 注意：其他已给出代码仅作为提示，可以修改


f1=open('data.txt','r')
f = open("univ.txt", "w")

txt=f1.readlines()
for i in txt:
    if 'alt=' in i:
        x=i.split('alt')
        x1=x[1].split('"')
        print(x1[1])
        f.write(x1[1]+'\n')
f.close()
