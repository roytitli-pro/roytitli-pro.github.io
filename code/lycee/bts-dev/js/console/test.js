// les variables
let nb1= 5;
let nb2= 10;
let resultat0= nb1 + nb2;
console.log("le resultat de l'addition est: " +resultat0);
//recontrée hoisting demander a afficher une valeur avant sa déclaration
//re declaration avec let, on nen peut pas re declarer le meme nom
//portée de la variable est globale avec var, mais on peut choisir local ou globale avec let
let produit= "chaussure";
let prix= 150;
let dispo= true;
//concaténantion avec l'opérateur +
console.log('Produit:' + produit + ', Prix: ' + prix + ', Disponible: ' + dispo);
//concaténation avec les template strings (guillemets inversés)
console.log(`Produit: ${produit}, Prix: ${prix}, Disponible: ${dispo}`);

//opérateurs arithmétiques + - * / %
let a=10;
let b=3;
let calcul= a + b;
console.log("resultat addition: " +calcul);
//modulo
let reste= a % b;
console.log("reste de la division: "+a+" par "+b+"est " +reste);
let calcul1= a - b;
console.log("resultat soustraction: " +calcul1);
let calcul2= a * b;
console.log("resultat multiplication: " +calcul2);
let calcul3= a / b;
console.log("resultat division: " +calcul3);

//les opérateurs d'incrémentation et décrémentation ++ --
a = 5;
console.log("valeur de a avant incrémentation: " +a);
a++;
console.log("valeur de a après incrémentation: " +a);
a--;
console.log("valeur de a après décrémentation: " +a);
//operateur de comparaison < > <= >= == === != !==
x= 5;
y= 10;
let resultat= x < y;
console.log("le resultat de la comparaison "+x+"<"+y+"  est: " +resultat);
let resultat1= x > y;
console.log("le resultat de la comparaison "+x+">"+y+"  est: " +resultat1);
let resultat2= x <= y; 
console.log("le resultat de la comparaison "+x+"<="+y+"  est: " +resultat2);
let resultat3= x >= y;
console.log("le resultat de la comparaison "+x+">="+y+"  est: " +resultat3);
let resultat4= x == y;
console.log("le resultat de la comparaison "+x+"=="+y+"  est: " +resultat4);
let resultat5= x === y;
console.log("le resultat de la comparaison "+x+"==="+y+"  est: " +resultat5);
let resultat6= x != y;
console.log("le resultat de la comparaison "+x+"!="+y+"  est: " +resultat6);
let resultat7= x !== y;
console.log("le resultat de la comparaison "+x+"!=="+y+"  est: " +resultat7);

//opérateurs logiques && || ! and, or, not
let age= 20;
let majeur= age >= 18 && age <= 65;
console.log("est majeur et pas encore à la retraite? " +majeur);
let enfant= age < 18 || age > 65;
console.log("est enfant ou à la retraite? " +enfant);
let pasMajeur= !majeur;
console.log("n'est pas majeur? " +pasMajeur);
let vieux= age > 65;
console.log("est vieux? " +vieux);
and
//opérateurs d'affectation = += -= *= /= %=
let c= 10;
console.log("valeur initiale de c: " +c);
c += 5;
console.log("valeur de c après c += 5: " +c);
c -= 3;
console.log("valeur de c après c -= 3: " +c);
c *= 2;
console.log("valeur de c après c *= 2: " +c);
c /= 4;
console.log("valeur de c après c /= 4: " +c);
c %= 3;
console.log("valeur de c après c %= 3: " +c);

//les conditions if, else if, else
if (age < 18) {
    console.log("vous êtes mineur");
}
else if (age >= 18 && age <= 65) {
    console.log("vous êtes majeur");
}   
else {
    console.log("vous êtes à la retraite");
}
//exercice pierre feuille ciseaux
let jouer= prompt("joueur 1: pierre, feuille ou ciseaux?");
let jouer2= prompt("joueur 2: pierre, feuille ou ciseaux?");
let pierre= "pierre";
let feuille= "feuille";
let ciseaux= "ciseaux";
if (jouer === jouer2) {
    console.log("égalité");
}
else if (jouer === pierre && jouer2 === feuille) {
    console.log("joueur 2 gagne");
}
else if (jouer === pierre && jouer2 === ciseaux) {
    console.log("joueur 1 gagne");
}   
else if (jouer === feuille && jouer2 === pierre) {
    console.log("joueur 1 gagne");
}
else if (jouer === feuille && jouer2 === ciseaux) {
    console.log("joueur 2 gagne");
}   
else if (jouer === ciseaux && jouer2 === pierre) {
    console.log("joueur 2 gagne");
}
else if (jouer === ciseaux && jouer2 === feuille) {
    console.log("joueur 1 gagne");
}

