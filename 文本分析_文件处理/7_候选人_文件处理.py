'''
输入文件 ： candidate0.txt
输出文件 ： candidate.txt
'''
inpu=open('candidate0.txt','r')
outp=open('candidate.txt','w')
txt=inpu.readlines()
for i in txt:
    
    i=i.strip()
    l=i.split()
    s=l[2:12]
    if all(int(t)>=60  for t in s):
        t2=l[0]+l[1]+'\n'
        outp.write(t2)
outp.close()
inpu.close()
    
