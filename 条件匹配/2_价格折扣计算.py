# 请在...处使用一行或多行代码替换
#
# 注意：请不要修改其他已给出代码

n = eval(input("请输入数量："))
a = int(n)
match  a:
    case 1:
        cost=160
    case 2|3|4:
        cost=160*0.9
    case t if t<=9 and t>=5:
        cost=160*0.8
    case t if t>=10:
        cost=160*0.7
    case _:
        cost="error"
cost=int(cost)
print("总额为:",cost)
