file1 = open('without_me.txt','r')
file2 = open('without_me_updated.txt','w')
for line in file1.readlines():
    if not (line.startswith('coding')):
        print(line)
        file2.write(line)

file2.close()
file1.close()
