#Rendez le fichier completé dans la zone de rendu correspondante sous le format nom_prenom_annexe1.py

#1) Predire le résultat des opérations suivantes, les tester et justifier si le resultat est different
#(indication: N'hésitez pas à mettre en commentaire la valeur des variables après l'execution d'une ligne)


#a opérations de base
print('question a')
#prediction:La valeur de `a` est la somme de 33 et 22.2, ce qui donne a = 55.2.
Ensuite, la valeur de `b` est le produit de `a` et 12, donc b = 55.2 * 12 = 662.4.
La condition `b == -b` est fausse car b est positif. Donc le résultat affiché sera 'non 55.2'.

a=33+ 22.2  # a = 55.2
b= a*12  # b = 662.4
if (b==-b):
    print('oui '+str(b))
else:
    print('non '+str(a))
#explication:
# La valeur de a sera 55.2 (addition de 33 et 22.2).
# Ensuite, b prendra la valeur de a multiplié par 12, soit 55.2 * 12 = 662.4.
# La condition (b==-b) est toujours fausse, car un nombre ne peut pas être égal à son opposé.
# Donc, le résultat affiché sera 'non 55.2'

2)
#prediction: On initialise `som` à 0, `comb` à 3 et `nb` à 5.
Ensuite, on effectue une boucle for qui itère de 0 à 4 (nb - 1).
Dans chaque itération, on ajoute la valeur de `i` à `som`.
Après la boucle for, on entre dans la boucle while tant que `som` est supérieur à `comb`.
Dans chaque itération, on met à jour `comb` en ajoutant le reste de la division de `som` par `comb`.
Le résultat final affiché sera la valeur de `comb` après la boucle while.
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
# La valeur de a est 120.
# La condition (a%b==0) est vraie puisque 120 est divisible par 5.
# La condition (b%a==b) est fausse, car 5 modulo 120 ne donne pas 5.
# Donc, on passe dans la partie "else" et b prend la valeur a-b (120-5 = 115).
# Le résultat affiché sera donc '115 et 120'


#b boucles
print('question b')
#prediction:La valeur de `a` est le reste de la division de 27 par -13, donc a = -12.
Ensuite, `b` est le reste de la division de `a` par 5, donc b = -12 % 5 = 3.
De même, `c` est le reste de la division de `a` par 33, donc c = -12 % 33 = -12.
Le résultat affiché sera "a = -12, b = 3, c = -12".
som=0
comb=3
nb=5
for i in range(nb):
    som= som+i
while som>comb:
    comb= comb +(som%comb)
print(comb)
#explication:
# La boucle "for" itère sur les valeurs de i allant de 0 à 4 inclus.
# À chaque itération, la variable somme s'incrémente de i (0+1+2+3+4 = 10).
# Ensuite, la boucle "while" s'exécute tant que somme est supérieure à comb.
# Dans chaque itération, comb prend la valeur de comb + (somme%comb), c'est-à-dire comb + (10%3).
# Les étapes de la boucle "while" sont les suivantes :
# - itération 1 : comb = 3 + (10%3) = 3 + 1 = 4
# - itération 2 : comb = 4 + (10%4) = 4 + 2 = 6
# - itération 3 : comb = 6 + (10%6) = 6 + 4 = 10
# - itération 4 : comb = 10 + (10%10) = 10 + 0 = 10
# Lors de la quatrième itération, la condition som>comb devient fausse, et la boucle s'arrête.
# Le résultat affiché sera donc '10'


#c modulo
print('question c')
#prediction:
a= 27 %-13  # a = -12
b= a % 5  # b = -2
c= a % 33  # c = -12
print( "a=",a, " b= ",b ," c=", c)  # a=-12, b=-2, c=-12
#explication:
# L'opérateur % (modulo) renvoie le reste de la division euclidienne.
# Pour a = 27 % -13, la division euclidienne de 27 par -13 donne un quotient -2 et un reste -12.
# Donc, a prend la valeur -12.
# Ensuite, b = a % 5 donne le reste de la division de -12 par 5, qui est -2.
# Enfin, c = a % 33 donne le reste de la division de -12 par 33, qui est également -12.
# Le résultat affiché sera 'a= -12, b= -2, c= -12'


#d calcul complexe
print('question d')
#prediction:La valeur de `n` est 37.0 et `m` est 37.
Ensuite, `n` est mis à jour en divisant sa valeur par le produit de `m` et 3.0, donc n = 37.0 / (37 * 3.0) ≈ 0.333.
Ensuite, `m` est mis à jour en prenant le reste de la division de `m` par `n`, donc m = 37 % 0.333 ≈ 0.074.
Le résultat affiché sera environ 0.074.
n= 37.0
m= 37
n= n/(m*3.0)
m= m%n
print(m)
#explication:

#Utile à court terme ????
def plus_grande_puissance_2(n):
 k = 0
    while 2 ** k <= n:
        k += 1
    return k - 1
    #retourne k la plus grande puissance de 2 telle que (2**k)<= n
    pass

def premier_diviseur(n):
    if n <= 1:
        return 0
    for i in range(2, n + 1):
        if n % i == 0:
            return i
    #Si n>1, renvoit le premier diviseur de n compris entre 2 et n
    #sinon, renvoit 0
    pass

#dure
def affiche_facteurs_premiers(n):
    if n <= 1:
        return
    while n > 1:
        diviseur = premier_diviseur(n)
        print(diviseur, end=' ')
        n = n // diviseur

# Exemple d'utilisation des fonctions :
print(plus_grande_puissance_2(10))  # Output: 3
print(premier_diviseur(120))  # Output: 2
affiche_facteurs_premiers(120)  # Output: 2 2 2 3 5
    # si n>1, affiche ses facteurs premier
    #ex: affiche_facteurs_premiers(120) affiche 2 2 2 3 et 5 (car 120=2*2*2*3*5)
    #indication: utilisez premier_diviseur et reflechissez à la particularité du diviseur qu'il renvoit
    pass

