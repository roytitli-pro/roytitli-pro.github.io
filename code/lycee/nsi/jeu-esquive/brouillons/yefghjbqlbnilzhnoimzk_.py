from turtle import*


   
def tab():
    return[[{'couleur': 'white'} for i in range(4)]for i in range(3)]
 
def plateau_vide(n,k):
    return[[{'couleur': 'white','occupant':'None'} for i in range(n)]for i in range(k)]

print (plateau_vide(2, 5))

def cercle(r, contour='black', fond=None):
    pendown()
    color(contour)
    if fond is not None:
        fillcolor(fond)
        begin_fill()
        
    circle(r)
    
    if fond is not None:
        end_fill()
        
    return

plateau= {'couleur':'white', 'motif':'', 'larg_bord':'0', 'coul_bord': 'brown'}

def fond_case(x_c,y_c,couleur='white'):
    fillcolor(couleur)
    pendown()
    begin_fill()
    for i in range(2):
        forward(x_c)
        right(90)
        forward(y_c)
        right(90)
    end_fill()
    return

def motif():
    cercle(100, 'black', None)
    return

def motif_case(x_c, y_c, motif):
    penup()
    right(90)
    forward(y_c/2)
    left(90)
    forward(x_c/2)
    pendown()
    motif()
    penup()
    backward(y_c/2)
    right(90)
    backward(x_c)
    left(90)
    
    return


def dessine_bord(x_c, y_c, coul_bord, taille_bord):
    penup()
    goto(x_c - taille_bord / 2, y_c - taille_bord / 2)
    pendown()
    color(coul_bord)
    pensize(taille_bord)
    return

def dessine_case(dict_case, x_c, y_c):
    couleur='white'
    if couleur in dict_case:
        couleur=dict_case[couleur]
    taille_bord= 0
    if taille_bord in dict_case:
        taille_bord=dict_case[taille_bord]
    coul_bord= 'brown'
    if coul_bord in dict_case:
        coul_bord= dict_case[coul_bord]
    
    fond_case(x_c,y_c,couleur='white')
    dessine_bord(x_c, y_c, coul_bord, taille_bord)
    
    if motif in dict_case:
        motif_case(x_c, y_c, motif)
    
    return


    
    
    
dessine_case({'couleur': 'brown', 'taille_bord': 2, 'coul_bord': 'blue', 'motif': motif }, 200, 200) 
    
