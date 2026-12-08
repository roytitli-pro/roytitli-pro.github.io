//calculatrice addition,soustraction,multiplication, division (avec gestion d'erreur si division par 0), permute, parité
function somme(){
    var a = document.getElementById("t1").value;
    var b = document.getElementById("t2").value;
    var c = Number(a) + Number(b);
    document.getElementById("resultat").value = c;
}
function soustraction(){
    var a = document.getElementById("t1").value;
    var b = document.getElementById("t2").value;
    var c = Number(a) - Number(b);
    document.getElementById("resultat").value = c;
}
function multiplication(){
    var a = document.getElementById("t1").value;
    var b = document.getElementById("t2").value;
    var c = Number(a) * Number(b);
    document.getElementById("resultat").value = c;
}
function division(){
    var a = document.getElementById("t1").value;
    var b = document.getElementById("t2").value;
    if (b == 0){
        document.getElementById("resultat").value = "Erreur: Division par 0";
    }   
    else {
        var c = Number(a) / Number(b);
        document.getElementById("resultat").value = c;
    }
}
function permute(){
    var a = document.getElementById("t1").value;
    var b = document.getElementById("t2").value;
    document.getElementById("t1").value
    = b;
    document.getElementById("t2").value
    = a;
}
function parite(){
    var a = document.getElementById("resultat").value;
    if (a % 2 == 0){
        document.getElementById("parite").value = "pair";
    }
    else {
        document.getElementById("parite").value = "impair";
    }   
}
function effacer(){
    document.getElementById("t1").value = "";
    document.getElementById("t2").value = "";
    document.getElementById("resultat").value = "";
    document.getElementById("parite").value = "";
}