mode_entier= True
def division_optimale(m,n):
    if mode_entier: #c'est vrai si en mode entier
        if m%n==0:# si la div tombe juste
            return m//n #on renvoit m/n sous forme d'entier
    mode_entier=False #on n'arrive ici si un de 2 if n'est pas vrai. Dans tous les cason finis en mode flottant
    return m/n

def recup_valeur(): #pas d'argument
    texte_n= input("entrez une valeur")
    if mode_entier:
        return int(texte_n)
    else:
        return float(texte_n)

def est_op_legale(texte):
    #decide si texte est l'une des opération valide
    if texte=="+":
        return True
    elif texte=="-":
        return True
    elif texte=="*":
        return True
    elif texte=="/":
        return True
    else:
        return False

def recup_commande():
    ope=""
    while not(est_op_legale(ope)):
        ope= input( "entrez une opération légale")
    return ope

def applique_ope(arg1,ope,arg2): #attention, ope est le texte de l'operateur à appliquer
    if ope=='/':
        return division_optimale(arg1,arg2)
    elif ope=='+':
        return arg1 +arg2
    elif ope== '-':
        return arg1 -arg2
    elif ope== '*':
        return arg1 * arg2
    else:
        print("operation inconnue")
        return
    
