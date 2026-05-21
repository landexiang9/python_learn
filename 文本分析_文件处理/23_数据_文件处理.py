#请在.....处填写多行表达式或语句
#不得修改其他代码

import jieba
fuhao=["，","：","、","。","；","“","”"]       
with open("data_19report.txt","r",encoding="utf-8") as f:
    all_txt=f.read()
    for ch in fuhao:
        all_txt=all_txt.replace(ch,'')
   
        ……
