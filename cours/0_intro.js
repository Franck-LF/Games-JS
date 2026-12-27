// Variables
let age_ = 45;            // Variable modifiable
const nom = "Dupont";    // Constante

// Les types de données
let texte = "Bonjour";       // String
let nombre = 123;             // Number
let decimal = 12.5;           // Number
let actif = true;             // Boolean
let valeur = null;            // Absence volontaire de valeur
let inconnu;                  // Undefined
let e;                      // Undefined
let f = [1, 2, 3];          // Array
let g = { x: 10 };          // Object

console.log(typeof texte);
console.log(typeof nombre);
console.log(typeof actif);

let a = 10;
let b = 3;

console.log(a + b);  // 13
console.log(a - b);  // 7
console.log(a * b);  // 30
console.log(a / b);  // 3.333...
console.log(a % b);  // 1
console.log(a ** b); // 1000

const numbers = [2, 5, 8, 11, 14];

// Filtrer les nombres pairs
const evenNumbers = numbers.filter(
    n => n % 2 === 0
);

// Calculer leur carré
const squares = evenNumbers.map(
    n => n ** 2
);

console.log("evenNumbers:", evenNumbers);
console.log("squares:", squares);

5 == "5"   // true car compare seulement la valeur
5 === "5"  // false car compare la valeur et aussi le type

let temperature = 25;

if (temperature > 30) {
    console.log("Il fait chaud");
} else if (temperature > 20) {
    console.log("Température agréable");
} else {
    console.log("Il fait frais");
}

let age = 30;
let autorise = age >= 18 && age <= 65;
console.log("Autorisé:", autorise);

for (let i = 0; i < 5; i++) {
    console.log(i);
}

let i = 0;

while (i < 5) {
    console.log(i);
    i++;
}

const nombres = [10, 20, 30];

for (const n of nombres) {
    console.log(n);
}

const personne = {
    nom: "Paul",
    age: 25
};

personne.age = 26;
console.log(personne);

// Fonctions
function addition(a, b) {
    return a + b;
}
console.log(addition(2, 3));

// fonction anonyme
const addition_a = function(a, b) {
    return a + b;
};
console.log(addition_a(2, 3));

// fonction fléchée
const addition_f = (a, b) => {
    return a + b;
};
console.log(addition_f(2, 3));

// fonction fléchée simplifiée
const addition_c = (a, b) => a + b;
console.log(addition_c(2, 3));