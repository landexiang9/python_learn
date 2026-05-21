sinfo=input()
lt=sinfo.split(',')
print("姓名,年龄")
for  strname in lt:
    sname=strname[:-2]
    sage=strname[-2:]
    print("{},{}".format(sname,sage))


