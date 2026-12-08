#Rendez le fichier completé dans la zone de rendu correspondante sous le format nom_prenom_annexe1.py

#1) Predire le résultat des opérations suivantes, les tester et justifier si le resultat est different
#(indication: N'hésitez pas à mettre en commentaire la valeur des variables après l'execution d'une ligne)


#a opérations de base
print('question a')
#prediction:
a=33+ 22.2
b= a*12
if (b==-b):
    print('oui '+str(b))
else:
    print('non '+str(a))
#explication:

#prediction:
a= 120
b= 5
if (a%b==0):
    if(b%a==b):
        a=-a
    b= a/b
else:
    b= a-b
a==b
print(str(b)+' et '+str(a))
#explication:


#b boucles
print('question b')
#prediction:
som=0
comb=3
nb=5
for i in range(nb):
    som= som+i
while som>comb:
    comb= comb +(som%comb)
print(comb)
#explication:

#c modulo
print('question c')
# prediction:
a= 27 %-13
b= a % 5
c= a % 33
print( "a=",a, " b= ",b ," c=", c) # discutez de cette syntaxe du print et souvenez vous en.
#explication:

#d calcul complexe
print('question d')
#prediction:
n= 37.0
m= 37
n= n/(m*3.0)
m= m%n
print(m)
#explication:



#2) completez/modifiez le code suivant pour qu'il affiche le bureau en charge du dossier de la 
# personne qui entre son nom

nom=input(" veuillez entre votre nom de famille")
if (('nom'<=m) and True):
    print(" les gens entre m et q vont au bureau 4")
elif False:
    print(" les gens entre r et v vont au bureau 7")
elif False:
    print(" les gens entre l et n vont au bureau 6")
else:
    sexe= input("indiquez votre sexe: F/H/Autre")
    if (sexe[0]== 'F'):
        print( "les femmes entre les entre a et k vont au bureau 1")
    elif (True or ((sexe[0]=='M')and (nom<= l) and (nom > a))):
        print(" les hommes entre a et k et les femmes entre x et z vont au bureau 10")
    else:
        print(" toutes les autres personnes vont au bureau 42")



#3 fonctions:
#remplacer pass par le code voulu pour que la fonction fasse ce que l'on veut
def exponentielle(n,p):
    #calcule n**p en utilisant que + et * (pas **)
    pass

def premier_diviseur(n):
    #Si n>1, renvoit le premier diviseur de n compris entre 2 et n
    #sinon, renvoit 0
    pass


def affiche_facteurs_premiers(n):
    # si n>1, affiche ses facteurs premier
    #ex: affiche_facteurs_premiers(120) affiche 2 2 2 3 et 5 (car 120=2*2*2*3*5)
    #indication: utilisez premier_diviseur et reflechissez à la particularité du diviseur qu'il renvoit
    pass

