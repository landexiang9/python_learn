height = float(input("what's  your height?"))
weight = float(input("what's your weight?"))

bmi = weight/(height**2)

print('your height is:',height,)
print('your weight is:',weight)
print('your bmi is:',bmi)
if bmi < 18.5 :
    print('too small')
elif bmi > 18.5 and bmi <=25:
    print('good')    
elif bmi >25 and bmi <= 28:
    print('heavy!')    
elif bmi >28 and bmi <= 32:
    print('fat')
else :
    print('too fat')
