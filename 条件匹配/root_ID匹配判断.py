ID = input('请输入你的ID:')
match ID:
    case 'admin':
        print('hello admin,but you dont is my admin')
    case 'landexiang':
        print('hello landexiang wellcome here,but you dont is he')
    case 'Blaudex':
        print('wow,you are admin!')
        print('happy every day!')
    case _:
        print('please go away,I dont know who you are')
