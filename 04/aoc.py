#!/bin/pypy3
import sys

file = "input.txt"
args = sys.argv[1:]
if len(args) == 1:
    file = args[0]

lines = open(file, "r").read().strip().split("\n")

colors = "roygbv"

def test(pattern, barcode):
    for n in range(len(barcode), step=len(pattern)):
        seg = barcode[n:]
        for nn in range(min(len(pattern), len(seg))):
            if seg[nn] != "?" and pattern[nn] != seg[nn]:
                return False
    return True

def cost(pattern, barcode):
    if pattern[-1] != "?":
        success = test(pattern, barcode)
        if success:
            return len(pattern)
        return cost(pattern + barcode[len(pattern)], barcode)

    min_cost = len(barcode)
    pattern = pattern[:-1]
    for c in colors:
        p_cost = cost(pattern + c, barcode)
        if p_cost == len(pattern) + 1:
            return p_cost
        if p_cost < min_cost:
            min_cost = p_cost
    return min_cost        

total = 0
for line in lines:
    total += cost(line[0], line)

print(total)
