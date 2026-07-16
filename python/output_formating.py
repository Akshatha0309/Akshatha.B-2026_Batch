Name = ['Anu', 'Banu', 'Sonu', 'Janu']
Place = ['Mysore', 'Mandya', 'Manglore', 'Banglore']
print('*'*50)
print('%-10s %-10s %2s'%('Id','Name','Place'))
print('*'*50)
for i in range(1, len(Name)+1):
    print('%-10s %-10s %2s'%(i, Name[i-1], Place[i-1]))
print('*'*50)

name = ['a', 'b', 'c']
age = [10,20,30]
print('-'*40)
print('%-12s %-12s %-12s'%('id', 'name', 'age'))
print('-'*40)
for i in range(1, len(name)+1):
    print('%-12s %-12s %-12s'%(i, name[i-1], age[i-1]))
print('-'*40)