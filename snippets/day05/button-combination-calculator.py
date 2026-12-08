import math
from itertools import product
from collections import deque
buttons = []
newBut = ""
butString = ""
functions = []
results = []

def appendVal(num, currentVal):
    if currentVal == 0:
        return int(num)
    else:
        return int(str(currentVal) + str(num))

def multiply(currentVal, num):
    return currentVal * int(num)

def replaceWith(replacable, newValue, currentVal):
    replacedValue = ""
    for number in str(currentVal):
        if number == replacable:
            replacedValue += newValue
        else:
            replacedValue += number
    return int(replacedValue)

def divide(currentVal, num):
    return math.floor(currentVal/int(num))

def octagonize(currentVal):
    return int(oct(currentVal)[2:])

def backspace(currentval):
    newVal = ""
    if currentval == 0:
        return currentval
    elif len(str(currentval)) == 1:
        return 0
    else:
        return int(str(currentval)[:-1])

def getButtonFunctions(list): #part 1 func
    displayValue = 0
    for item in list:
        if "*" in item:
            displayValue = multiply(displayValue, item[1::len(item)-1])
        elif "->" in item:
            replacables = item.split("->")
            displayValue = replaceWith(replacables[0], replacables[1], displayValue)
        elif "/" in item:
            displayValue = divide(displayValue, item[1:])
        elif item == "oct":
            displayValue = octagonize(displayValue)
        elif item == "bksp":
            displayValue = backspace(displayValue)
        else:
            displayValue = appendVal(item, displayValue)
    return displayValue

with open ("snippets/day05/input.txt") as button:
    butString = str(button.readlines())
    for x in butString:
        if x != "[" and x != "]" and x != "'":
            newBut += x
    buttons = newBut.split(" ")

def tryAllCombinations(l):
    results = set()
    for i in range(1, 4):
        for possible in product(l, repeat=i):
            result = getButtonFunctions(list(possible))
            results.add(result)
    return results

def AddUniqueResults(list):
    unique = tryAllCombinations(list)
    print("Part 1 answer is: " + str(sum(unique)))

def pressButton(item, displayValue): #part two button func
    if "*" in item:
        return multiply(displayValue, item[1:])

    elif "->" in item:
        replacables = item.split("->")
        return replaceWith(replacables[0], replacables[1], displayValue)

    elif "/" in item:
        return divide(displayValue, item[1:])

    elif item == "oct":
        return octagonize(displayValue)

    elif item == "bksp":
        return backspace(displayValue)

    else:
        return appendVal(item, displayValue)

def partTwo(buttons):
    results = set()
    queue = deque([0])

    results.add(0)

    while queue:
        current = queue.popleft()

        for button in buttons:
            newValue = pressButton(button, current)

            if newValue > 9999: #ignores if would be 4 digit num
                continue

            if newValue not in results:
                results.add(newValue)
                queue.append(newValue)

    print("Part 2 answer is:", sum(results))

AddUniqueResults(buttons)
partTwo(buttons)