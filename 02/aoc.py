#!/bin/pypy3
import sys

file = "input.txt"
args = sys.argv[1:]
if len(args) == 1:
    file = args[0]

lines = open(file, "r").read().strip().split("\n")

waypoints = "roygbv"

for program in lines:
    total = 0
    pos = "r"
    for n in program:
        s = waypoints.index(pos)
        e = waypoints.index(n)
        pos = n
        dist = e - s
        if dist <= 0:
            dist += 6
        total += dist
    print(total)
    
