def printLines(l):
    print(l, end="")

# def isEqualWithQuestionmark(qm, other):
#     # try to compare letter for letter where ? can be any value
#     # BUT if questionmark becomes a value than lock that value

#     for 
#     print("kakka")

def isPattern(line, pattern):
    patlen = len(pattern)
    for i in range(0, len(line), patlen):
        linepart = line[i:i+patlen]
        if len(linepart) < patlen:
            if not pattern.startswith(linepart):
                return False
        else:
            if pattern != linepart:
                return False
    return True

def getLettersInPattern(line):
    currentPattern = ""
    for letter in line:
        currentPattern += letter
        if isPattern(line, currentPattern):
            return len(currentPattern)


# with open ("snippets/day04/input.txt") as pattern:
#     count = 0
#     while True:
#         line = pattern.readline()
#         if line == "": break
#         printLines(line)
#         count += getLettersInPattern(line)


print("The cost is: " + str(getLettersInPattern("ovyvoovy"))) #result should be 5