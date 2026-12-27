/*
 * Le DOM : manipuler une page HTML
 * C'est une des grandes différences avec Python et C++.
 * JavaScript peut directement modifier une page web grâce au DOM (Document Object Model).
 */

// Imaginons ce HTML :

// <h1 id="titre">Bonjour</h1>
// <button id="bouton">Clique-moi</button>

// On peut récupérer un élément :

const titre = document.getElementById("titre");

// Modifier son contenu :

titre.textContent = "Bienvenue !";

// Modifier son style :

titre.style.color = "red";

// Récupérer un élément avec un sélecteur CSS :

const bouton = document.querySelector("#bouton");

// Les événements
// On peut déclencher une fonction lorsqu'un utilisateur clique sur un bouton.

bouton.addEventListener("click", () => {

    titre.textContent = "Tu as cliqué !";

});