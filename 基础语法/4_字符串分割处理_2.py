# 以下代码为提示框架
# 请在...处使用一行或多行代码替换
#
# 注意：提示框架代码可以任意修改，以完成程序功能为准


file=open('PY301-SunSign.csv','r',encoding='gbk')
ls = []
for i in file:
    i=i.replace('\n','')
    ls.append(i.split(','))

txt=''
for x in range(114514):
    a=input('请输入星座序号(例如,5):')
    a1=a.split()
    for t in ls:
        for s in a1:
            if int(s)>12:
                  print("输入星座序号有误！")
                  break

            elif s==t[0]:
                print("{}({})的生日是{}月{}日至{}月{}日之间".format(t[1],t[4],t[2][:-2],t[2][-2:],t[3][:-2],t[3][-2:]))

                break     
            

