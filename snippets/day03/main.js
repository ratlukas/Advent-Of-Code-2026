const button = document.getElementById("button");
const forest = document.getElementById("forest");
const output = document.getElementById("output");
const checkbox = document.getElementById("checkbox");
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
    if (checkbox.checked) {
        advancedFinder();
    }
    else {
        patternFinder();
    }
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

function advancedFinder(){ //Tämä funktio toteutettu tekoälyn avustuksella
    const trees = new Set(treeCoords.map(t => `${t.x},${t.y}`));
    let count = 0;
    for (const a of treeCoords) {
        for (const b of treeCoords) {
            if (a === b) continue;
            const dx = b.x - a.x;
            const dy = b.y - a.y;
            const cx = b.x - dy, cy = b.y + dx;
            const dX = a.x - dy, dY = a.y + dx;
            if (trees.has(`${cx},${cy}`) && trees.has(`${dX},${dY}`)) {
                count++;
            }
        }
    }
    squareCount = count / 4; //jaetaan 4, koska ohjelma löytää joka per joka kulma saman neliön
}

button.addEventListener("click", scanForest)