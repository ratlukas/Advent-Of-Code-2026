const button = document.getElementById("button");
const forest = document.getElementById("forest");
const output = document.getElementById("output");
let treeSets;
let line;
let treeCoords = [];
let treeCount;
let squareCount;
let rowCount;
let treeGap;

function scanForest(){
    treeSets = [];
    treeCoords = [];
    treeSets = forest.value.split(" ");
    rowCount = 1
    for (let i = 0; i < treeSets.length;) {
        lineScanner(treeSets[i]);
        i++;
    }
    patternFinder();
}

function lineScanner(line) {
    for (let i = 0; i < line.length;) {
        if (line[i] === "#") {
            treeCoords.push({
                x: i,
                y: rowCount
            });
        }
        i++;
    }
    rowCount++;
}

function patternFinder(){
    for (let i = 0; i < treeCoords.length;) {
        treeGap = [];
        for (let u = 0; u < treeCoords.length; u++) {
            if (u <= i) continue;
            if (treeCoords[i].y == treeCoords[u].y) {
                treeGap.push(
                    
                )
            }
        }
        i++;
    }
}

button.addEventListener("click", scanForest)