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

for a in range(len(buttons)):
    for b in range(len(buttons)):
        for c in range(len(buttons)):
            output = press(0, buttons[a])
            output = press(output, buttons[b])
            output = press(output, buttons[c])
            outputs.add(output)

print(sum(outputs))
