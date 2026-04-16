file = open("code.txt","r")
program = []
current_location = 0
output = [0]
for line in file:
    for i in range(0,len(line)):
        program.append(line[i])
file.close()
i = 0
while i < len(program):
    if output[current_location] == 256:
        output[current_location] = 0
    if program[i] == ">":
        current_location += 1
        try:
            output[current_location]
        except:
            output.append(0)
    elif program[i] == "<" and current_location > 0:
        current_location -= 1
    elif program[i] == "+":
        output[current_location] += 1%256
    elif program[i] == "-":
        output[current_location] -= 1%256
    elif program[i] == ".":
        print(output[current_location])
    elif program[i] == ",":
        x = input()
        try:
            int(x)
        except:
            print("Type error. One byte denary integer accepted only")
        else:
            if int(x) > 255:
                print("Type error. One byte denery integer accepted only.")
            else:
                output[current_location] = x
    elif program[i] == "[":  #NEED TO TEST
        if output[current_location] == 0:
            while program[i] != "]":
                i += 1
            i += 1
    elif program[i] == "]":  #UNFINISHED
        if output
    i += 1
