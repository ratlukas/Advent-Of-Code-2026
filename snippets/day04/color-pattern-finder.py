def compareLetter(l1: str, l2: str) -> str | None: 
    if l1 == l2: return l1
    
    if l1 == "?": return l2
    if l2 == "?": return l1

    return None;

def isEqualOrStartsWith(pattern: str, linepart: str) -> str | None:
    newPattern = ""

    for l1, l2  in zip(pattern, linepart):

        newLetter = compareLetter(l1, l2);
        if newLetter is None: 
            return None
        else: 
            newPattern += newLetter

    return newPattern

def isPattern(line: str, pattern: str) -> bool:
    patlen = len(pattern)

    for i in range(0, len(line), patlen):
        linepart = line[i:i+patlen]

        newPattern = isEqualOrStartsWith(pattern, linepart)
        if newPattern is None:
            return False
        else:
            pattern = newPattern 

    return True

def getPatternLengthInString(line: str) -> int:
    currentPattern = ""
    for letter in line:
        currentPattern += letter
        if isPattern(line, currentPattern):
            return len(currentPattern)

    return 0;

part = input("Part one or two answer? (1/2)\n>")

with open ("snippets/day04/input.txt") as pattern:
    count = 0
    if part == "1":
        while True:
            line = pattern.readline().strip("\n");
            if line == "": break
            count += getPatternLengthInString(line)
        print(f"$Your part 1 answer is: {count}")
    if part == "2":
        megaLine = ""
        while True:
            line = pattern.readline().strip("\n");
            if line == "": break
            megaLine += line;
        count += getPatternLengthInString(megaLine)
        print(f"Your part 2 answer is: {count}")
    else:
        print("Invalid input")
