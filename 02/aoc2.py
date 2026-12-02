#!/bin/pypy3
import sys

file = "input.txt"
args = sys.argv[1:]
if len(args) == 1:
    file = args[0]

lines = open(file, "r").read().strip().split("\n")

waypoints = "roygbv"

def distance(start, end):
    s = waypoints.index(start)
    e = waypoints.index(end)
    dist = e - s
    if dist <= 0:
        dist += len(waypoints)
    return dist
    
for program in lines:
    keys = {}
    for n in program:
        if not n in keys:
            keys[n] = 0
        keys[n] += 1

    total = 0
    pos = "r"
    while len(keys) > 0:
        i = waypoints.index(pos)
        for n in range(len(waypoints)):
            k = waypoints[(i - n) % len(waypoints)]   
            if k in keys:
                v = keys[k] - 1
                if v > 0:
                    keys[k] = v
                else:
                    del keys[k]
                total += distance(pos, k)
                pos = k
                break
    print(total)
   
