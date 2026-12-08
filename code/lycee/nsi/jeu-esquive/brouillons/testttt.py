from turtle import*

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

def motif():
    cercle(100, 'black', None)
    return

def motif_case(x_c, y_c, motif):
    penup()
    right(90)
    forward(y_c)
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

motif_case(200, 200, motif)


def dessine_bord(x_c, y_c, coul_bord, taille_bord):
    fond_case(x_c, y_c, coul_bord)
    forward (x_c-taille_bord)
    fond_case(x_c, y_c, coul_bord)
    right(90)
    forward(y_c-taille_bord)
    fond_case(x_c, y_c, coul_bord)
    left(90)
    fond_case(x_c, y_c, coul_bord)
    forward (x_c-taille_bord)
    fond_case(x_c, y_c, coul_bord)
    right(90)
    forward(y_c-taille_bord)
    fond_case(x_c, y_c, coul_bord)
    left(90)
    
    
        
    return

dessin_bord(200, 200, 'brown', 3)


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

