//tableau en javascript
let utilisateur = ["admin", "moderator", "guest"];
//acceder a un element du tableau, on utilise l'index, qui commence a 0
console.log(utilisateur[0]); //admin

const tabl = utilisateur;
console.log(tabl[1]); //moderator

//ajouter un element au tableau au debut
utilisateur.unshift("superadmin");
console.log(utilisateur); //["superadmin", "admin", "moderator", "guest"]

//ajouter un element a la fin du tableau
utilisateur.push("newuser");
console.log(utilisateur); //["superadmin", "admin", "moderator", "guest", "newuser"]

//supprimer le premier element du tableau
utilisateur.shift();   
console.log(utilisateur); //["admin", "moderator", "guest", "newuser"]

//supprimer le dernier element du tableau
utilisateur.pop();  
console.log(utilisateur); //["admin", "moderator", "guest"]

//supprime 1 element a partir de l'index 1
utilisateur.splice(1,1); //supprimer l'element a l'index 1
console.log(utilisateur); //["admin", "guest"]

const tabIndex = new Array();
const nbElements = new Array(5); //tableau de 5 elements vides


//en js recommande creer des tableaux avec []
const tabIndex2 = [];
const nbElements2 = new Array(5); //tableau de 5 elements vides

//connaitre la taille d'un tableau
console.log("taille du tab utilisateur:"+utilisateur.length); //2

//affiche tous les elements du tableau avec une boucle for quand on connait la taille
for (let i=0; i<utilisateur.length; i++){
    console.log("Element "+i+" : "+utilisateur[i]);
}