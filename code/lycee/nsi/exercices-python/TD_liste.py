# On va manipuler des listes d'entiers

#1 définir 4 listes contenant un nombre different d'éléments 
# que l'on utilisera par la suite pour tester notre code.
Lst1= [0]
Lst2= [1,3]
Lst3= [6]*13
Lst0= []
#2
def indice(l,val):
    # renvois -1 si val n'est pas dans l et l'indice de l'une de ses occurences sinon.
    for i in range(len(l)):
        if val==l[i]:
            return i
    return -1

printe(indice(Lst2,2))

#3
def double_un(l,val):
    # double la valeur de l'une des occurence de val dans l et ne renvois rien
    pass

#4
def retire(l,val):
    # retire TOUTES les occurences de val dans l et ne renvois rien.
    #faites attention au cas retire([1,2,2,3],2)
    pass
#5
def retire_compre(l1,l2):
    #utilisez la definition en comprehension des liste pour construire et renvoyer la liste 
    # composée des éléments de l1 qui ne sont pas dans l2 (dans le même ordre que dans l1)
    pass

#6 un grand classique: un tri (tri par selection)
def indice_minimum(l):
    #renvois l'indice du plus petit élément de l
    pass

def extrait_minimum(l):
    #avec indice_minimum, enlève le plus petit élément de l et le renvois
    pass

def deplace_minimum(source, dest):
    #extrait le minumum de source et l'ajoute à la fin de dest
    pass

def tri(l):
    #definis une liste vide dest, puis tant que l n'est pas vide,
    #  déplace le minimum de l vers dest. Ensuite, renvoit dest
    pass


#7 testez vos fonctions et utilisez les.
