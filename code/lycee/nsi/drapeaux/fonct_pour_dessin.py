from turtle import *

def droite(xd,yd,xf,yf,coul="black"):
    up()#on arête de dessiner pour mettre la tortue au départ de la droite
    goto(xd,yd)
    if coul is not None:#utile pour avoir une methode simple pour déplacer la tortue sans dessin
        color(coul)
        down()
    goto(xf,yf)
    down()#comme ça meme quand on deplace la tortue, elle se remets à dessiner
    return



def rectangle(xp,yp,long,haut,coul="black",fond=None):
    up()#on arête de dessiner pour mettre la to#rtue au départ du rectangle
    goto(xp,yp)
    if coul is not None:#si il y a un contour
        color(coul)
        down()
    if fond is not None:#si il y a un fond
        fillcolor(fond)
        begin_fill()
    setheading(0)#on refait regarder la tortue à droite
    for i in range(2):#on dessine 2 fois un demi-rectangle
        forward(long)#coté horizontal
        right(90)
        forward(haut)#coté vertical 
        right(90)
    if fond is not None:#on fini le remplissage du fond
        end_fill()
    return

def cercle(xc,yc,r,coul="black",fond=None):
    up()
    goto(xc,yc)
    forward(r)
    left(90)
    if coul is not None: #contour
        color(coul)
        down()
    if fond is not None:#debut du fond
        fillcolor(fond)
        begin_fill()
    #setheading(0) inutile car le cercle est orthogonal tout rayon du cercle

    circle(r)
    if fond is not None:
        end_fill()
    return




