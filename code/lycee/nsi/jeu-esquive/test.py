from turtle import*

board = [[{'couleur': 'white'} for _ in range(4)] for _ in range(3)]

def plateau_vide(n, k):
    return [[{'couleur': 'white', 'occupant': None} for _ in range(k)] for _ in range(n)]
print(plateau_vide(200,200))

def fond_case(x_c, y_c, couleur):
    penup()
    color(couleur)
    fillcolor(couleur)
    goto(x_c, y_c)
    begin_fill()
    for _ in range(4):
        forward(xc)
        right(90)
    end_fill()

def motif_case(x_c, y_c, motif):
    penup()
    goto(x_c + xc / 2, y_c + yc / 2)
    motif(circle)
    
def dessine_bord(x_c, y_c, coul_bord, taille_bord):
    penup()
    color(coul_bord)
    pensize(taille_bord)
    goto(x_c, y_c)
    turtle.pendown()
    forward(xc)
    right(90)
    forward(yc)
    right(90)
    forward(xc)
    right(90)
    forward(yc)
    penup()

def dessine_case(dict_case, x_c, y_c):
    if 'couleur' in dict_case:
        fond_case(x_c, y_c, dict_case['couleur'])
    if 'motif' in dict_case:
        motif_case(x_c, y_c, dict_case['motif'])
    if 'coul_bord' in dict_case and 'taille_bord' in dict_case:
        dessine_bord(x_c, y_c, dict_case['coul_bord'], dict_case['taille_bord'])

def dessine_ligne(ligne_case, x_c, y_c):
    x_offset = 0
    for case in ligne_case:
        dessine_case(case, x_c + x_offset, y_c)
        x_offset += xc

def dessine_plateau(plateau, xc, yc):
    y_offset = 0
    for ligne in plateau:
        dessine_ligne(ligne, x_c, y_c + y_offset)
        y_offset += yc
