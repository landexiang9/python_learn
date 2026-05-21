#
# 在____________上补充代码
# 在……上补充一行或多行代码
# 


fi = open("data301.txt","r")
ss=fi.read()
print(ss.count("<a"))


fi.seek(0)
count = 0
ls = []
ls2=[]
flag = 0
count=ss.count('JPG')
ls=fi.readlines()

for i in ls:
    if  'http' and "JPG"in i:
        t=i.split('"')
        for s in t:
            if 'http' in s:
                ls2.append(s+"\n")

fi.close()
print(count)


fp = open("images.txt","w")
fp.writelines(ls2)
fp.close()

