file = open("code.txt",r)
program = []
output = []
for line in file:
    for i in range(0,len(line)):
        program.append(line[i])
print(program)