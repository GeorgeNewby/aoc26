#!/bin/pypy3
import sys

file = "input.txt"
args = sys.argv[1:]
if len(args) == 1:
    file = args[0]

buttons = open(file, "r").read().strip().replace("[", "").replace("]", "").split(" ")

def press(value, button):
    if button == "bksp":
        str_value = str(value)
        if len(str_value) <= 1:
            return 0
        return int(str_value[:-1])
    if button == "oct":
        return int(oct(value)[2:])
    if button[0] == "*":
        return value * int(button[1:])
    if button[0] == "/":
        return value // int(button[1:])
    if "->" in button:
        [a, b] = button.split("->")
        return int(str(value).replace(a, b))
    return int(str(value) + button)

outputs = set()
searched = set()
q = []

for b in buttons:
    q.append((0, b))

while len(q) > 0:
    (value, button) = q.pop(-1)
    output = press(value, button)
    if output > 9999:
        continue
    outputs.add(output)
    searched.add((value, button))
    for b in buttons:
        if not (output, b) in searched:
            q.append((output, b))

print(sum(outputs))
