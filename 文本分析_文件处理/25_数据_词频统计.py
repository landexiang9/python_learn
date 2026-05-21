#请在.....处填写多行表达式或语句
#不得修改其他代码

import jieba
fuhao=["，","：","、","。","；","“","”"]       
with open("data_19report.txt","r",encoding="utf-8") as f:
    all_txt=f.read()
    for ch in fuhao:
        all_txt=all_txt.replace(ch,'')
    lt=jieba.lcut(all_txt)
    print('/'.join(lt))
    d={}
    for i in lt:
        if len(i)>1:
            d[i]=d.get(i,0)+1
    ls=list(d.items())
    ls.sort(key=lambda x:x[1],reverse=True)
    print('高频词top5如下:')
    for i in range(5):
        print(ls[i][0]+':'+str(ls[i][1]))
        
   
    
