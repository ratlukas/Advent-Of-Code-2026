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
    treeSets = []; //tyhjentää listan
    treeCoords = []; //tyhjentää listan
    treeSets = forest.value.split(" "); //erittelee kaikki rivit ja laittaa listaan
    rowCount = 1 //asetta rivit alkamaan ykkösestä
    squareCount = 0;
    for (let i = 0; i < treeSets.length;) {
        lineScanner(treeSets[i]);
        i++;
    }
    patternFinder();
    output.innerHTML = squareCount;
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
    const trees = new Set(treeCoords.map(t => `${t.x},${t.y}`));
    for (let i = 0; i < treeCoords.length;) {
        const a = treeCoords[i];
        for (let u = 0; u < treeCoords.length; u++) {
            const b = treeCoords[u];
            if (b.y <= a.y || b.x <= a.x) continue;
            if (b.x - a.x !== b.y - a.y) continue;
            if (trees.has(`${b.x},${a.y}`) && trees.has(`${a.x},${b.y}`)) {
                squareCount++;
            }
        }
        i++;
    }
}

button.addEventListener("click", scanForest)