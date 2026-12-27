let nombres = [1, 2, 3, 4];

nombres.push(5);      // Ajoute à la fin
nombres.pop();        // Supprime le dernier
nombres.length;       // Taille
nombres[0];           // Premier élément
nombres.includes(3); // Vérifie la présence
console.log(nombres.length, nombres[0], nombres.includes(3));
console.log(nombres);


const nombres_2 = [1, 2, 3, 4];

const doubles = nombres_2.map(x => x * 2);
console.log(doubles); // [2, 4, 6, 8]

// Filtres
const pairs = nombres_2.filter(x => x % 2 === 0);
console.log(pairs); // [2, 4]

// Reduce
const somme = nombres.reduce(
    (acc, valeur) => acc + valeur,
    0
);
console.log(somme); // 10