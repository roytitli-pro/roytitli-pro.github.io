//calcul moyenne
function calcul_moyenne(){
    var n1 = prompt("saisir la note 1 :");
    var n2 = prompt("saisir la note 2 :");
    var n3 = prompt("saisir la note 3 :");

    var somme   = (Number(n1) + Number(n2) + Number(n3)) / 3;

    document.writeln("La somme est : " + (Number(n1) + Number(n2) + Number(n3)) + "<br>");
    document.writeln("La moyenne est : " + somme + "<br>");

    var moyenne = somme/3;

    if (moyenne < 10) {
        document.writeln("Vous êtes recalé");
    }

    else {
        document.writeln("Vous êtes admis");
    }
}

//age majorite
function age(){
    var age = prompt("saisir votre âge :");

    if (age < 18) {
        document.writeln("Vous êtes mineur");
        document.bgColor = "red";
    }   
    else {
        document.writeln("Vous êtes majeur");
        document.bgColor = "green";
    }
}

//nom et prenom
function nom(){
    var nom = prompt("saisir votre nom :");
    var prenom = prompt("saisir votre prénom :");
    document.writeln("Bonjour " + prenom + " " + nom);
}

//changer de fond d'ecran avec la couleur saisie
function fond(){
    let couleur = prompt("saisir une couleur (en anglais) :");
    if (couleur == "rouge" || couleur == "red"){
        document.bgColor = "red";
    }           
    else if (couleur == "vert" || couleur == "green"){
        document.bgColor = "green";
    }
    else if (couleur == "bleu" || couleur == "blue"){
        document.bgColor = "blue";
    }   
    else if (couleur == "jaune" || couleur == "yellow"){
        document.bgColor = "yellow";
    }
    else {
        document.writeln("Couleur non reconnue");
    }
}   
