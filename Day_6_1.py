import os

import networkx as nx
import matplotlib.pyplot as plt

part1 = False


file = r"Input_Files\Day_6.txt"


cwd = os.getcwd()
path = os.path.join(cwd,file)


G = nx.Graph()

grid = []

with open(path,"r") as f:
    for lines in f:
        grid.append(lines.strip().split())


for items in grid:
    from_num,too_num = items[0].split("-")

    too_num = too_num.split(",")

    G.add_node(int(from_num))

    for num in too_num:#
        G.add_node(int(num))
        G.add_edge(int(from_num),int(num))

print(nx.center(G))
