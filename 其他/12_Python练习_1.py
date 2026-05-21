#请在.....处填写多行表达式或语句
#不得修改其他代码

img = [0.244, 0.832, 0.903, 0.145, 0.26, 0.452]
filter = [0.1,0.8,0.1]
res = []

for i in range(len(img)-2):
    k=0
    for t in range(3):
        k+=img[i+t]*filter[t]
        print(f'k={k:.3f},filter[{t}]={filter[t]:.3f},img[{i}+{t}]={img[t+i]:.3f}')
    
    res.append(k)
for r in res:
    print('{:<10.3f}'.format(r),end = '')

