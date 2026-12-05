import os
import time

part1 = False

start = time.perf_counter()

file = r"Input_Files\Day_5.txt"


cwd = os.getcwd()
path = os.path.join(cwd,file)

def rule_distributer(i,current_number):
    try:
        i = int(i)
        new_num = int_rule(i,current_number)
    except:
        if i[0] == "o":
            new_num = oct_rule(current_number)

        elif i[0] == "*":
            new_num = mult_rule(i,current_number)
        elif "-" in i:
            new_num = instance_rule(i,current_number)
        elif i[0] == "/":
            new_num = div_rule(i,current_number)
            
        elif i == "bksp":
            new_num = bksp(current_number)

    if len(str(new_num))>4:
        current_number = int(str(new_num)[1:])
    else:
        current_number = new_num
    return current_number


def int_rule(i,current_number):
    if current_number == 0:
        return i
    current_number*=10
    current_number+=i
    return(current_number)

def oct_rule(current_number):
    current_number = int(oct(current_number)[2:])
    return current_number

def mult_rule(i,current_number):
    current_number*=int(i[1:])
    return current_number

def instance_rule(i,current_number):

    two_numbs = i.split("->")
    new_str = ""
    current_number = str(current_number)
    for num in current_number:
        if num == str(two_numbs[0]):
            new_str += str(two_numbs[1])
        else:
            new_str += num
    return int(new_str)

def div_rule(i,current_number):
    i = int(i[1:])


    return current_number//i

def bksp(current_number):
    current_number = current_number//10


    return(int(current_number))

grid = []

with open(path,"r") as f:
    for lines in f:
        grid.append(lines.strip().split())

grid = [i.strip("[]") for i in grid[0]]


memo = {}

def reach(number, remaining):
    if remaining == 0:
        return {number}

    key = (number, remaining)
    if key in memo:
        return memo[key] #

    results = set()
    for button in grid:
        new_number = rule_distributer(button, number)
        results.update(reach(new_number, remaining-1))

    memo[key] = results
    return results

numbs = reach(0,6)



end = time.perf_counter()
print(sum(numbs))
print(end-start)