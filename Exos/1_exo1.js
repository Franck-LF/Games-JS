const joueurs = [
    { nom: "Alice", score: 1200, niveau: 5 },
    { nom: "Bob", score: 800, niveau: 3 },
    { nom: "Charlie", score: 2000, niveau: 8 },
    { nom: "David", score: 500, niveau: 2 },
    { nom: "Eve", score: 1600, niveau: 6 }
];

console.log(joueurs)

function score_over_1000() {
    let lst = [];
    for (const elt of joueurs) {
        if (elt.score > 1000) {
            lst.push(elt.nom);
        }  
    }
    return lst;
};

console.log(score_over_1000())

const score_over_1000_2 = () => {
    return joueurs
        .filter(joueur => joueur.score >= 1000)
        .map(joueur => joueur.nom)
}

console.log(score_over_1000_2())

function extract_name() {
    let lst = [];
    for (const elt of joueurs) {
        lst = lst.concat(elt.nom)
    }
    return lst;
};

console.log(extract_name());

const extract_name_2 = () => {
    return joueurs.map(joueur => joueur.nom)
}

console.log(extract_name_2())

const somme = joueurs.reduce(
    (acc, valeur) => acc + valeur.score,
    0
);
console.log(somme);

class Joueur {

    constructor(nom, score) {
        this.nom = nom;
        this.score = score;
    }

    afficher() {
        console.log(`${this.nom} Score : ${this.score}`)
    }
}

const joueur = new Joueur(joueurs[0].nom, joueurs[0].score)
joueur.afficher()

const joueurs_2 = [...joueurs];

joueurs.sort((a, b) => {
    if (a.score < b.score) {
        return 1
    }
    if (a.score > b.score) {
        return -1
    }
    if (a.score == b.score) {
        return 0
    }
});

console.log(joueurs)

const joueurs_3 = [...joueurs].sort((a, b) => b.score - a.score);

console.log(joueurs_3); 

