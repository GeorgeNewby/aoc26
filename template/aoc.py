#!/bin/pypy3
import sys

file = "input.txt"
args = sys.argv[1:]
if len(args) == 1:
    file = args[0]

lines = open(file, "r").read().strip().split("\n")

for line in lines:
    print(line)
    