#请完善如下代码,不得修改其他代码
#PY103.py

a, b, c = eval(input())
ls = []
for i in range(c):
    t=a*b**i
    ls.append(str(t))
print(",".join(ls))

