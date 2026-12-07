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


with open ("snippets/day04/input.txt") as pattern:
    count = 0
    while True:
        line = pattern.readline().strip("\n");
        if line == "": break
        count += getPatternLengthInString(line)
    print(count)


