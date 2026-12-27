class Personnage {

    constructor(nom, vie) {
        this.nom = nom;
        this.vie = vie;
    }

    attaquer() {
        console.log(this.nom + " attaque !");
    }
}

const joueur = new Personnage("Alex", 100);

joueur.attaquer();


// Héritage

class Guerrier extends Personnage {

    constructor(nom, vie, force) {
        super(nom, vie);
        this.force = force;
    }

    attaquer() {
        console.log("Attaque avec " + this.force + " dégâts");
    }
}

const guerrier = new Guerrier("Tom", 200, 30)

guerrier.attaquer()