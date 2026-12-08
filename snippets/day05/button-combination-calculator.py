buttons = []
newBut = ""
butString = ""
with open ("snippets/day05/input.txt") as button:
    butString = str(button.readlines())
    for x in butString:
        if x != "[" and x != "]" and x != "'":
            newBut += x
    buttons = newBut.split(" ")

print(buttons)