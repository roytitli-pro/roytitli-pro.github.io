//exercice pierre feuille ciseaux, joueur peut jouer 3 fois avec tableau et boucle contre l'ordinateur
let jouer= prompt("joueur 1: pierre, feuille ou ciseaux?");
let pierre= "pierre";
let feuille= "feuille";
let ciseaux= "ciseaux";
let essais= 3;
for (let i=0; i<essais; i++){
    console.log("Essai numéro: " + (i+1));
}
let ordinateur= Math.floor(Math.random() * 3);
0= pierre
1= feuille
2= ciseaux
if (ordinateur === 0){
    ordinateur= pierre;
}
else if (ordinateur === 1){
    ordinateur= feuille;
}
else {
    ordinateur= ciseaux;
}
console.log("Ordinateur a choisi: " + ordinateur);
if (jouer === ordinateur){
    console.log("Egalité!");  
}
else if ((jouer === pierre && ordinateur === ciseaux) || (jouer === feuille && ordinateur === pierre) || (jouer === ciseaux && ordinateur === feuille)){
    console.log("Joueur 1 gagne!");
}
else {
    console.log("Ordinateur gagne!");
}

