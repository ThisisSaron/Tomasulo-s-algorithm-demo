### CYCLE DURATIONS ###
lodc = 2 #assuming the data is in cache
addc = 2 #also for SUB
mulc = 10
divc = 40
    ###

test_Case = 4

if test_Case == 1:
    inst_stack = ["ADD F1 F5 F2",
                  "DIV F0 F3 F1",
                  "SUB F5 F1 F2",
                  "MUL F3 F2 F4",
                  "LOD F2 45+ R3",
                  "LOD F1 34+ R2"]
elif test_Case == 2:
    inst_stack = ["ADD F1 F4 F2",
                  "SUB F4 F1 F5",
                  "MUL F1 F1 F3",
                  "ADD F3 F7 F8",
                  "MUL F1 F5 F6",
                  "DIV F9 F7 F8",
                  "DIV F2 F3 F4"]
elif test_Case == 3:
    inst_stack = ["ADD F1 F4 F2",
                  "SUB F4 F1 F5",
                  "MUL F1 F1 F3",
                  "ADD F3 F7 F8",
                  "MUL F1 F5 F6",
                  "DIV F4 F2 F6",
                  "DIV F2 F3 F4"] #NEEDS F3 F4 F5 F6 F7 F8 TRUE
else:
    inst_stack = ["ADD F1 F4 F2",
                  "SUB F4 F1 F5",
                  "MUL F1 F1 F3",
                  "ADD F3 F7 F8",
                  "MUL F1 F5 F6",
                  "DIV F4 F5 F6",
                  "DIV F4 F5 F6",
                  "DIV F2 F3 F4"] #NEEDS F3 F4 F5 F6 F7 F8 TRUE


clock_cycle = 0
while inst_stack:
    instruction = inst_stack.pop()
    inst,target,reg2,reg3 =instruction.split() 
    if inst == "LOD":
        print(f"Instruction '{instruction}' started at clock cycle {clock_cycle}" )
        clock_cycle += lodc
        print(f"Instruction '{instruction}' finished at clock cycle {clock_cycle}" )

    elif inst == "ADD" or inst == "SUB":
        print(f"Instruction '{instruction}' started at clock cycle {clock_cycle}" )
        clock_cycle += addc
        print(f"Instruction '{instruction}' finished at clock cycle {clock_cycle}" )

    elif inst == "MUL":
        print(f"Instruction '{instruction}' started at clock cycle {clock_cycle}" )
        clock_cycle += mulc
        print(f"Instruction '{instruction}' finished at clock cycle {clock_cycle}" )

    elif inst == "DIV":
        print(f"Instruction '{instruction}' started at clock cycle {clock_cycle}" )
        clock_cycle += divc
        print(f"Instruction '{instruction}' finished at clock cycle {clock_cycle}" )

    clock_cycle += 1