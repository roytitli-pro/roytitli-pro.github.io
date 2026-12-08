from turtle import*
def carre(n,l):
    goto(0,0)
    for i in range(2):
        forward(n)
        left(90)
        forward(l)
        left(90)
print(carre(300,400))

    
def tab():
    return[[{'couleur': 'white'} for i in range(4)]for i in range(3)]
 
def plateau_vide(n,k):
    return[[{'couleur': 'white','occupant':'None'} for i in range(n)]for i in range(k)]

print (plateau_vide(2, 5))

def cercle(xp, yp, r, contour='black', fond=None):
    penup()
    goto(xp, yp - r)
    pendown()
    color(contour, fond)
    begin_fill()
    circle(r)
    end_fill()
    return

plateau= {'couleur':'white', 'motif':'', 'larg_bord':'0', 'coul_bord': 'brown'}
def fond_case(x_c,y_c,couleur):
    print(plateau)
    
def motif_case(x_c, y_c, motif):
    print(cercle)
    speed(2)
    color("red")
    pensize(2)
    begin_fill()
    fillcolor("red")
    left(140)
    forward(224)
    for _ in range(200):
        right(1)
        forward(2)
        left(120)
    for _ in range(200):
        right(1)
        forward(2)
        forward(224)
        end_fill()
    mainloop()

    


def dessine_bord(x, y, coul_bord, taille_bord):
    penup()
    goto(x - taille_bord / 2, y - taille_bord / 2)
    pendown()
    color(coul_bord)
    pensize(taille_bord)

    for _ in range(4):
        forward(200 - taille_bord) 
        left(90)
        speed(2)
        penup()
        goto(-100, 100)
turtle.pendown()
turtle.color("blue")
turtle.begin_fill()
for _ in range(4):
    turtle.forward(200)
    turtle.right(90)
turtle.end_fill()


dessine_bord(-100, 100, "red", 10)  


turtle.hideturtle()


turtle.mainloop()

def dessine_ligne(ligne_case, x_c,y_c):
    