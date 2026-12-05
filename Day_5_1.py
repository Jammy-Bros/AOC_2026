import os
import copy
import itertools


part1 = False


file = r"Input_Files\Day_5.txt"

numbs = []


cwd = os.getcwd()
path = os.path.join(cwd,file)

def rule_distributer(i,current_number):
    
    try:
        i = int(i)
        current_number = int_rule(i,current_number)
    except:
        if i[0] == "o":
            current_number = oct_rule(current_number)

        elif i[0] == "*":
            current_number = mult_rule(i,current_number)
        elif "-" in i:
            current_number = instance_rule(i,current_number)
        elif i[0] == "/":
            current_number = div_rule(i,current_number)
            
        elif i == "bksp":
            current_number = bksp(current_number)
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

all_orders = list(itertools.product(grid,repeat=3))




for items in all_orders:
    current_number = 0

    for instruction in items:
        current_number = rule_distributer(instruction,current_number)
    
    if current_number not in numbs:
        numbs.append(current_number)