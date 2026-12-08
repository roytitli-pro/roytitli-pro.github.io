//switch une alternative aux multimedia if else if
let jour= "lundi";
//switch ici jour permet de test la valeur
//de la variable jour si elle est egale a
//lundi ou mardi
switch(jour){
    //switch uitlise la comparaison strictement
    //valeur type de donne exacte
    //chaque case represente une condition et il faut que la valeur et logique
    case "lundi":
    alert("Aujourd'hui on est lundi");
    break;
    case "mardi":
    alert ("Aujourd'hui on est mardi");
    break;
    default:
    alert("Aujourd'hui on est ni lundi ni mardi")
}

//exo switch avec gestion de roles(admin, moderator, guest)
let role = prompt("Enter your role(guest, moderator, admin)")
switch(role){
    case "admin":
        console.log("You have full access.");
    break;
    case "moderator":
        console.log("You can view or edit the content.");
    break;
    case "guest":
        console.log("You can view content.");
    break;
    default:
        console.log("Role not recognized.")
}
if (role === "admin"){
    console.log("You have full access.");
}
else if (role === "moderator"){
    console.log("You can view or edit the content.");
}
//relplace if else c'est l'operateur ternaire
role === "admin" ? console.log("Welcome to the admin dashboard.") 
: console.log("ça ne marche pas.");

//exo switch avec des conditions multiples
let nomProduit= "Ordinateur";
let prix = 13.00;
let disponible= True;
switch(true){
    case (nomProduit === "Ordinateur" && prix >= 10 && disponible):
        console.log("Produit: " + nomProduit + ", Prix: " + prix + ", Disponible: " + disponible);
    break;
    case (nomProduit === "Smartphone" && prix < 5 && disponible):
        console.log("Produit: " + nomProduit + ", Prix: " + prix + ", Disponible: " + disponible);
    break;
    
    default:
        console.log("Produit non disponible ou critéres non remplis.");
    
}

//truthy values et falsy values


