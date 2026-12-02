waypoints = "roygbv"
program = "bgoogvbbggggbbbooovvbbggobroovrobbbbrgrbbgbgbvbbbgrvgbggvbvvrovorbgvbvbrbobvvobgbbgbgorvbgrgrgvgorbrrbroobgvgbbogvvrvvrbvoovorgovbvbbrvrrbvrvbrrbgbgbvrbggoroobbvovbgvvovvbovbvgoovbvvvovrrobobvovggbvrovvgbvovgrrovggbvggvrogorbogvoorbvvbvbovrrobbrorvgvggvrrgrogvorvorobbvrvrogovrgbobbrbbvgogogorgbbgvrvobvrvovbrvvrvoooovrrvgvgboobrgobbrbovorgbvbgbbbrbgbrorogrobobgbogvvrrovrrgrorvbrobgbvvoorbggbgrbvgbobovgbgrgbrgborroggorbogogvovgbrbrrroobovorobgorooggbgvorggrbbbboooovrbbrvbggbvrbbvovgobbbvvoovorbrgvrogbovvrbvbgbgvgvgbrobbgooogbrggorbrgbrgobbogvbgbgbbvobbgvbgrorgrogbvorborbrvgvobrbvoovbvvbvvrrgbgrvvbrbbobbvgvoororooooborrbbbgvovogogrgorbobrbggvoorgrovvogrrrbrgbvbrboobvobovvrrvbbvrvovbgrgvvbvvggovrobogvggobbvvbogbbvbvrvvbvvvogbbvorgggbgrrgvrrrbvogrbrbgggobvbgvgbbbbgborooobbrbrvobbbrgboorbrvvobvbrvovovrborvobbborbrobrrbgvvobooogbvbvovrvbvvbrvgvbbobovvvorbrrvvgrobvgbboogrbrbovgrovbrgbbggvgooovbrogogrgbbvogvggobogrgrrvvvbvbvbgobggvbbgrvbvrrorbgvvgogrbovogrorrgvrrvobbgvobbbvovrbbvggrobovvbbrvvgrrbgobbbgrrbgrgobbgrvgoborogvbgvgboogbbvovrgvbrorobbvvbvvoorvbbgvvborb"
start = "r"

def distance(s, pr):
    prev = s
    travel = 0
    for i in pr:
        length = distChecker(prev, i)
        travel += length
        prev = i
    print(f"The length of the travel is {travel}")

def distChecker(src, dest):
    dist = waypoints.index(dest) - waypoints.index(src)
    if dist <= 0:
        dist += len(waypoints)
    return dist

def sorting(prog):
    sorted = ""
    avail = list(waypoints)
    prev = avail[0]
    for w in waypoints:
        used = w
        furthdist = 0
        for x in avail:
            checkdist = distChecker(prev, x)
            if checkdist > furthdist:
                used = x
                furthdist = checkdist
        for p in prog:
            if p == used:
                sorted += p
        avail.pop(avail.index(used))
    print(sorted)
    return sorted

distance(start, program) #prints part 1 solution
newlist = sorting(program) #saves the sorted list to a new variable
distance(start, newlist) #prints part 2 solution
