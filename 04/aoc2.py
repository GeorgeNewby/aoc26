#!/bin/pypy3
import sys

file = "input.txt"
args = sys.argv[1:]
if len(args) == 1:
    file = args[0]

barcode = "".join(open(file, "r").read().strip().split("\n"))

colors = "roygbv"

for n in range(1, len(barcode)):
    success = True
    seqs = []
    for ci in range(len(barcode), step=n):
        seqs.append(barcode[ci:ci+n])
    for i in range(n):
        candidate = []
        for seq in seqs:
            if i < len(seq):
                candidate.append(seq[i])
        p = "?"
        for c in candidate:
            if c == "?":
                continue
            if p == "?":
                p = c
            elif p != c:
                success = False
                break
        if not success:
            break
    if success:
        print(n)
        break
