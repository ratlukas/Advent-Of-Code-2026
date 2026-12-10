function getNeighbors(input) {
    splittedInput = input.split("\n"); // spilts every row into one item in a list ex. "7-8\n6-9,8" -> ["7-8", "6-9,8"]
    let neighbors = {};
    for (const instruction in splittedInput) { 
        let id = splittedInput[instruction].split("-")[0]; //splits by - to list and then takes the first value in the list (aka the id)
        let connections = splittedInput[instruction].split("-")[1].split(","); //takes the second part of the list aka the connections and splits them by comma so ["9,8"] -> ["9", "8"]
        if (neighbors[id] == undefined) {
            neighbors[id] = []; // makes empty list so we can push elements in, without this got a bunch of "undefined" in my lists
        }
        connections.forEach(element => {
            if (!neighbors[id].includes(element)) { //if element isnt already listed as a connection of if
                neighbors[id].push(element);
            }
            
            if (neighbors[element] == undefined) { // makes empty list if element isnt defined yet
                neighbors[element] = [];
            }

            if (!neighbors[element].includes(id)) { //if id isnt already listed as a connection of element
                neighbors[element].push(id);
            }
        });
    }

    return neighbors
}

function getDistance(neighbors, start) {
    const distance = { [start]: 0 }; // sets distance to itself as 0
    const queue = [start]; //makes list queue and adds itself to start with
    for (let i = 0; i < queue.length; i++) {
        const current = queue[i];
        for (const next of neighbors[current]) {
            if (distance[next] === undefined) { //if it isnt yet in distance object:
                distance[next] = distance[current] + 1; //adds itself to the object with its distance
                queue.push(next); // adds next to the queue
            }
        }
    }
    return distance
}

function findCenter(neighbors) {
    const corners = Object.keys(neighbors).filter(id => neighbors[id].length === 2); // Gets all the corners, by filtering which ids have a neighbor list of two
    const distance = corners.map(c => getDistance(neighbors, c)); // gets the distance from every corner to every id

    let center;
    let min = Infinity;
    for (const id in neighbors) {
        const comparible = Math.max(...distance.map(d => d[id])) // finds out how far the current comparable id is from its farthest corner and saves as a variable
        if (comparible < min) { // sees if its smaller than our current smallest found value and saves it as the min if it is
            min = comparible;
            center = id;
        }
    }
    return center //returns the id with the smallest found min aka the one closest to its farthest corner: the center
}

async function getText() {
    rawInput = await fetch("input.txt"); //fetches the input.txt
    inputText = await rawInput.text(); //saves it as text to a variable
    console.log("The center is: " + findCenter(getNeighbors(inputText)));
}

getText()