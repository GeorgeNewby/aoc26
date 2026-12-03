#!/bin/pypy3
import sys

file = "input.txt"
args = sys.argv[1:]
if len(args) == 1:
    file = args[0]

lines = open(file, "r").read().strip().split("\n")

trees = set()

y_len = len(lines)
x_len = len(lines[0])

for y, line in enumerate(lines):
    for x, c in enumerate(line):
        if c == '#':
            trees.add((x, y))

def count_squares(tree):
    (x, y) = tree
    count = 0
    for i in range(1, x_len-x):
        for j in range(0, y_len-y):
            tr = (x+i, y+j)
            br = (x+i-j, y+j+i)
            bl = (x-j, y+i)
            if tr in trees and br in trees and bl in trees:
                count += 1        
    return count

total = 0
for tree in trees:
    total += count_squares(tree)
    
print(total)
