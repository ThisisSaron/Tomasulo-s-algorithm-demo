
### CYCLE DURATIONS ###
lodc = 2 #assuming the data is in cache
addc = 2 #also for SUB
mulc = 10
divc = 40
    ###


### RESERVATION STATIONS ###
lod_res = {"res1" : [False,0], "res2" : [False,0], "res3":[False,0]}
add_res = {"res1" : [False,0], "res2" : [False,0], "res3":[False,0]}
mul_res = {"res1" : [False,0], "res2" : [False,0], "res3":[False,0]}
    ###

### FLOATING POINT REGISTERS ###
fp_reg = {"F0":False,"F1" : False,"F2":False,"F3":True,"F4":True,"F5":True,"F6":True,"F7":True,"F8":True,"F9":True}
    ###


### TEST CASES ###
test_Case = 4

if test_Case == 1: ## regular
    inst_stack = ["ADD F1 F5 F2",
                  "DIV F0 F3 F1",
                  "SUB F5 F1 F2",
                  "MUL F3 F2 F4",
                  "LOD F2 45+ R3",
                  "LOD F1 34+ R2"]

elif test_Case == 2: ##efficieny with longer instructions
    inst_stack = ["ADD F1 F4 F2",
                  "SUB F4 F1 F5",
                  "MUL F1 F1 F3",
                  "ADD F3 F7 F8",
                  "MUL F1 F5 F6",
                  "DIV F9 F7 F8",
                  "DIV F2 F3 F4"]
 

elif test_Case == 3: ## Data Dependency
    inst_stack = ["ADD F1 F4 F2",
                  "SUB F4 F1 F5",
                  "MUL F1 F1 F3",
                  "ADD F3 F7 F8",
                  "MUL F1 F5 F6",
                  "DIV F4 F2 F6",
                  "DIV F2 F3 F4"]

else: ##full reservation station
    inst_stack = ["ADD F1 F4 F2",
                  "SUB F4 F1 F5",
                  "MUL F9 F1 F3",
                  "ADD F3 F7 F8",
                  "MUL F1 F5 F6",
                  "DIV F7 F9 F6",
                  "DIV F4 F5 F6",
                  "DIV F2 F3 F4"]
    ###


clock_cycle = 0

while clock_cycle < 500:
    if inst_stack:
        peek = inst_stack[-1]
        inst,target,reg2,reg3 = peek.split()


        ### ADDING INSTRUCTIONS TO THE RESERVATION STATIONS ###
        #   LOAD STATION    #
        if inst == "LOD":
            for res in lod_res:
                if not lod_res[res][0]:
                    lod_res[res][0] = inst_stack.pop()
                    lod_res[res][1] = lodc
                    print(f"Instruction '{lod_res[res][0]}' was started at clock cycle {clock_cycle}" )
                    break
        
        #   ADD AND SUB STATION    #   
        elif inst == "ADD" or inst == "SUB":
            for res in add_res:
                if not add_res[res][0]:#checking if there is an empty reservation station
                    add_res[res][0] = inst_stack.pop() #dequeue the instruction
                    add_res[res][1] = addc #setting the clock-cycle
                    print(f"Instruction '{add_res[res][0]}' was started at clock cycle {clock_cycle}")
                    break

        #   MUL STATION   #
        elif inst == "MUL":
            for res in mul_res:
                if not mul_res[res][0]:
                    mul_res[res][0] = inst_stack.pop()
                    mul_res[res][1] = mulc
                    print(f"Instruction '{mul_res[res][0]}' was started at clock cycle {clock_cycle}")
                    break
        
        elif inst == "DIV":
            for res in mul_res:
                if not mul_res[res][0]:
                    mul_res[res][0] = inst_stack.pop()
                    mul_res[res][1] = divc
                    print(f"Instruction '{mul_res[res][0]}' was started at clock cycle {clock_cycle}")
                    break
        ###

    for res in lod_res:
        if lod_res[res][0]:
            inst,target,reg2,reg3 = lod_res[res][0].split()
            lod_res[res][1] -= 1
            if lod_res[res][1] == -1:
                fp_reg[target] = True
                print(f"Instruction '{lod_res[res][0]}' finished at clock cycle {clock_cycle}")
                lod_res[res][0] = False
                lod_res[res][1] = 0

    for res in add_res:
        if add_res[res][0]:
            inst,target,reg2,reg3 = add_res[res][0].split()
            if fp_reg[reg2] and fp_reg[reg3]: #check if both input parameters are ready
                add_res[res][1] -= 1
                if add_res[res][1] == -1:#if the cycle is done
                    fp_reg[target] = True #write the tareget register
                    print(f"Instruction '{add_res[res][0]}' finished at clock cycle {clock_cycle}")
                    add_res[res][0]= False ## empty reservation station
                    add_res[res][1] = 0
    
    for res in mul_res:
        if mul_res[res][0]:
            inst,target,reg2,reg3 = mul_res[res][0].split()
            if fp_reg[reg2] and fp_reg[reg3]:
                mul_res[res][1] -= 1
                if mul_res[res][1] == -1:
                    fp_reg[target] = True
                    print(f"Instruction '{mul_res[res][0]}' finished at clock cycle {clock_cycle}")
                    mul_res[res][0]= False
                    mul_res[res][1] = 0



    clock_cycle += 1
