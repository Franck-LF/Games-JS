// Les modules
// Pour organiser ton code en plusieurs fichiers, JavaScript utilise les modules ES.

// Dans maths.js :

export function addition(a, b) {
    return a + b;
}

export const PI = 3.14159;

// Dans main.js :

import { addition, PI } from "./maths.js";

console.log(addition(2, 3));

// Tu peux également exporter une valeur par défaut :

export default class Joueur {
    // ...
}

// Puis :

import Joueur from "./Joueur.js";

