from turtle import*

board = [[{'couleur': 'white'} for _ in range(4)] for _ in range(3)]

def plateau_vide(n, k):
    return [[{'couleur': 'white', 'occupant': None} for _ in range(k)] for _ in range(n)]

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
        
import turtle
import random 
import time
vitesse_boules_de_feu = 1 
vitesse_arbre = 20 
nb_boules_min = 1 
nb_boules_max = 2 
temps_attente_max = 5
screen = turtle.Screen() 
screen.setup(width=400, height=400) 
screen.bgcolor("black") 
screen.title("Jeu d'esquive") 
arbre = turtle.Turtle() 
arbre.shape("square") 
arbre.color("green") 
arbre.shapesize(stretch_wid=1, stretch_len=4) 
arbre.penup() 
arbre.goto(0, -250) 
boules_de_feu = [] 

def creer_boule_de_feu(): 
    boule = turtle.Turtle() 
    boule.shape("circle") 
    boule.color("red") 
    boule.penup() 
    boule.speed(0) 
    x = random.randint(-290, 290) 
    y = -290 
    boule.goto(x, y) 
    boule.dy = -vitesse_boules_de_feu 
    boules_de_feu.append(boule)
def aller_a_gauche(): 
    x = arbre.xcor() 
    if x > -250: 
        x -= vitesse_arbre 
        arbre.setx(x) 
        
def aller_a_droite(): 
    x = arbre.xcor() 
    if x < 250: 
        x += vitesse_arbre 
        arbre.setx(x)
        
def collision(boule, arbre): 
    distance = boule.distance(arbre) 
    if distance < 250: 
        return True 
    else: 
        return False 
    
screen.listen() 
screen.onkeypress(aller_a_gauche, "Left") 
screen.onkeypress(aller_a_droite, "Right") 

def update_game(): 
    nb_boules = random.randint(nb_boules_min, nb_boules_max) 
    for _ in range(nb_boules): 
        creer_boule_de_feu()
        
    for boule in boules_de_feu:
        y = boule.ycor() 
        y += boule.dy 
        boule.sety(y) 
         
        if collision(boule, arbre): 
            screen.bgcolor("red") 
            time.sleep(1) 
            screen.bgcolor("black") 
            arbre.goto(0, -250)
        
        if y < -200: 
            boule.clear() 
            boule.hideturtle() 
            boules_de_feu.remove(boule)
            
    screen.update() 
    screen.ontimer(update_game, random.randint(1000, temps_attente_max * 1000)) 
update_game() 
turtle.done()