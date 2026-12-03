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
    for n in range(1, min(x_len-x, y_len-y)):
        tr = (x, y+n)
        bl = (x+n, y)
        br = (x+n, y+n)
        if tr in trees and bl in trees and br in trees:
            count += 1
        
    return count

total = 0
for tree in trees:
    total += count_squares(tree)
    
print(total)
