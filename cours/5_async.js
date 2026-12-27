/*
- Les callbacks
- Les Promises
- async / await
*/



/*
 *   Les Promises
 *   Une Promise représente une opération qui n'a pas encore terminé son exécution.
 */

const promesse = new Promise((resolve, reject) => {

    let succes = true;

    if (succes) {
        resolve("Opération réussie");
    } else {
        reject("Erreur");
    }

});


// On peut récupérer le résultat avec .then() :

promesse.then(resultat => {
    console.log(resultat);
});


// Et gérer les erreurs :

promesse.catch(erreur => {
    console.log(erreur);
});



/*
    async / await
    C'est la syntaxe moderne, beaucoup plus lisible.
*/

async function recupererDonnees() {

    const resultat = await promesse;

    console.log(resultat);

}

// await attend la résolution de la Promise sans bloquer l'ensemble du programme.

// Exemple concret avec une API :

async function obtenirUtilisateur() {

    const response = await fetch(
        "https://jsonplaceholder.typicode.com/users/1"
    );

    const utilisateur = await response.json();

    console.log(utilisateur.name);
}

obtenirUtilisateur();

