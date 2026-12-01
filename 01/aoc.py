#!/bin/pypy3
import sys

file = "input.txt"
args = sys.argv[1:]
if len(args) == 1:
    file = args[0]

lines = open(file, "r").read().strip().split("\n")

counts = {}
for line in lines:
    if not line in counts:
        counts[line] = 0
    counts[line] += 1
    
sorted_counts = sorted(counts.items(), key=lambda item: item[1], reverse=True)

a = int(sorted_counts[0][0])
b = int(sorted_counts[1][0])
c = int(sorted_counts[2][0])

total = a * b * c

print(total)
