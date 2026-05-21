# 
# 以下代码仅供参考。
fil=open('data.txt','r',encoding='utf-8')
out=open('clean.txt','w',encoding='utf-8')
txt=fil.read()
for i in txt:
    if i not in "，。、？“：\n” ；（）【】《》 —— ":
        out.write(i)
fil.close()
out.close()


