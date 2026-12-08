for nr in range(100):
    print(nr)

print("---------"*4)
for i in range(1,11):
    print(i)

print("---------"*4)
for step in range(0,15,3):
    print(step)

seasons={'Spring','Summer','Autumn','Winter'
         'Spring','Summer','Autumn','Winter'
         'Spring','Summer','Autumn','Winter'
         'Spring','Summer','Autumn','Winter'
         'Spring','Summer','Autumn','Winter'
         'Spring','Summer','Autumn','Winter'}
for season in seasons:
    print(season)

print("---------"*4)
for i in range(0,len(seasons),5):
    print(seasons[i])

print("---------"*4)
word='computer works for us!'
words=word.split(' ')
for c in word:
    print(c)

logs=['Executed1','Executed2','Executed3','Executed4','Executed5','Executed6',]
for log in logs:
    if log=='Error':
        break
    else:
        print(log)

print("---------"*4)
for log in logs:
    if log=='Error':
        continue
    else:
        print(log)