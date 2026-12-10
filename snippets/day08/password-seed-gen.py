from math import isqrt

seed = "gwcsktvn"
start = 1573
start2 = start + 100000000000000
length = 16

# test values:
# seed = "abcde"
# start = 60
# length= 8

def generateSeed(seed, start, length):
    seedGen = ""
    step = 0
    while True:
        for x in seed:
            if len(seedGen) < start-1+length: # runs loop until long enough to get password
                if step == 0:
                    seedGen = seed # if at the first step just set the seed as the generated seed
                else:
                    seedGen += seedGen[step-1:step-1+step][::-1] # add a reversed step length part of the generated seed starting at the step-1 character. example. seedGen = abc and step = 2 then we add "cb" to the seed
                step += 1
            else:
                return seedGen

def getPassword(generated, start, length):
    return generated[start-1:start-1+length] # cuts a piece of the generated password starting from our start point (-1 accounting for indexing starting at 0) to the desired length 

def characterAtIndex(seed, i): #this part was really hard i am still very confused
    while i >= len(seed):
        offset = i - len(seed) # how far from the end of the end of the seed index is
        addedCharacters = (1 + isqrt(1 + 8 * offset)) // 2 # basically the "block" of added characters calculated with hard math stuff i had to ask ai for help with

        while addedCharacters * (addedCharacters -1 ) // 2 > offset: # checks if value is too big and makes it lower if necessary
            addedCharacters -= 1
        while addedCharacters * (addedCharacters + 1) // 2 <= offset: # checks if value is too low and makes it higher if necessary
            addedCharacters += 1

        position = offset - addedCharacters * (addedCharacters - 1) // 2 # gets the characters position in its "block"

        i = 2 * addedCharacters - 2 - position # mirrors cuz this bomba challenge uses some bullshitttt
    return seed[i]

def partTwoPassword(seed, start, length):
    return "".join(characterAtIndex(seed, start-1 + x) for x in range(length)) # gets the character at every point in the password and joins it to one string
            
gen = generateSeed(seed, start, length)
print("Part 1 password is: " + getPassword(gen, start, length))

print("Part 2 password is: " + partTwoPassword(seed, start2, length))