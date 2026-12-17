import os

file_path='./example1.txt'
if os.path.isfile(file_path):
    file=open(file=file_path,mode='r')

    content=file.read()
    print(content)
    file.close()
else:
    file=open(file_path)
