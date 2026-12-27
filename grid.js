
const taille = document.getElementById("taille");
const grille = document.getElementById("grille");

function creerGrille() {
  const n = Number(taille.value);
  grille.innerHTML = "";
  grille.style.display = "grid";
  grille.style.gridTemplateColumns = `repeat(${n}, 50px)`;

  for (let i = 0; i < n * n; i++) {
    const cellule = document.createElement("div");
    cellule.style.height = "50px";
    cellule.style.border = "1px solid black";
    grille.appendChild(cellule);
  }
}

taille.addEventListener("change", creerGrille);
creerGrille();