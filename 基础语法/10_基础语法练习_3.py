#请完善如下代码
#在....处填写多行代码，不得修改其他代码
#PY202.py


while True:
    s = input("请输入不带数字的文本:")
    for i in s:
        if i in "0123456789":
            break
    else:
        break
print(len(s))
