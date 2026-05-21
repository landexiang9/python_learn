#
# 在……上补充一行或多行代码
#
import jieba
s = input("请输入一段中文文本，句子之间以逗号或句号分隔：")
slist=jieba.lcut(s)
line=[]
for i in slist:
   if i in "，。":
      continue
   line.append(i)
   print(i,end='/')

m= len(line)  
print("\n中文词语数是：{}\n".format(m))
print('\n')
coun=-1

h=0
for i in slist:
   coun=coun+1
   if i in "，。":
      lines1=''.join(slist[h:coun])
      h=coun+1
      print(f'{lines1:^20}')
   

      
      



