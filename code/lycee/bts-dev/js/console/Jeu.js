//exercice pierre feuille ciseaux
let jouer= prompt("joueur 1: pierre, feuille ou ciseaux?");
let jouer2= prompt("joueur 2: pierre, feuille ou ciseaux?");
let pierre= "pierre";
let feuille= "feuille";
let ciseaux= "ciseaux";
if (jouer === jouer2) {
    console.log("égalité");
}
else if (jouer === pierre && jouer2 === feuille || jouer === feuille && jouer2 === pierre || jouer === ciseaux && jouer2 === ciseaux) {
    console.log("joueur 2 gagne");
}
else if (jouer === pierre && jouer2 === ciseaux || jouer === ciseaux && jouer2 === pierre || jouer === feuille && jouer2 === ciseaux) {
    console.log("joueur 1 gagne");
}   
else {
    alert('erreur lors de la saisie');
}

//nom et prenom
nom= "Roy";
prenom= "Titli";
let nom= prompt("quel est votre nom?");
let prenom= prompt("quel est votre prénom?");
if (nom === "Roy" && prenom === "Titli"){
    console.log("Bonjour " +prenom+ " " +nom+ ", bienvenue sur notre site!");
}
else if (nom === "Roy" && prenom !== "Titli" || nom !== "Roy" && prenom === "Titli"){
    console.log("Nom ou Prénom incorrect");
}
//si l’utilisateur saisit un format vide ou invalide (chiffres, caractères spéciaux, etc.)
else if ( /[^a-zA-Z]/.test(nom) || /[^a-zA-Z]/.test(prenom) || nom === "" || prenom === "") {
    console.log("Erreur de saisie");
}

