const joueur = {
    nom: "Alex",
    age: 22,
    score: 1500
};

console.log(joueur.nom);
console.log(joueur["age"]);

joueur.score = 2000;
joueur.niveau = 5;

delete joueur.age;

for (const cle in joueur) {
    console.log(cle, joueur[cle]);
}

const { nom, age } = joueur;

console.log("nom : ", nom);
console.log("age : ", age);

