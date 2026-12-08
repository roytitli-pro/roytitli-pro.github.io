import turtle
import random 
import time

screen = turtle.Screen() 
screen.setup(width=1000, height=1000) 
screen.bgcolor("white") 
screen.title("Jeu d'esquive")

vies = 3
boules_esquivees = 0

arbre = turtle.Turtle() 
arbre.shape("square") 
arbre.color("green") 
arbre.shapesize(stretch_wid=1, stretch_len=4) 
arbre.penup() 
arbre.goto(0, -250) 

boules_de_feu = [] 

vitesse_boules_de_feu = 10
vitesse_arbre = 20 
nb_boules_min = 1 
nb_boules_max = 1
temps_attente_max = 5

def creer_boule_de_feu(): 
    x = random.randint(-400, 400)
    y = 400
    boule = turtle.Turtle()
    boule.setpos(x, y)
    boule.penup()
    boule.shape("circle") 
    boule.color("red") 
    boule.penup() 
    boule.speed(0) 
    boule.goto(x, y) 
    boule.dy = -vitesse_boules_de_feu 
    boules_de_feu.append(boule)

def aller_a_gauche(): 
    x = arbre.xcor() 
    if x > -400: 
        x -= vitesse_arbre 
        arbre.setx(x) 
        
def aller_a_droite(): 
    x = arbre.xcor() 
    if x < 400: 
        x += vitesse_arbre 
        arbre.setx(x)

def collision(boule, arbre): 
    distance = boule.distance(arbre) 
    if distance < 20:
        return True 
    else: 
        return False 
    
def afficher_score():
    turtle.clear()
    turtle.penup()
    turtle.goto(-250, 250)
    turtle.write("Vies restantes: " + str(vies), align="left")
    turtle.goto(250, 250)
    turtle.write("Boules esquivées: " + str(boules_esquivees), align="right")

def esquiver_boule():
    global boules_esquivees
    boules_esquivees += 1
    afficher_score()

def toucher_tortue():
    global vies
    vies -= 1
    afficher_score()
  
def update_game(): 
    nb_boules = random.randint(nb_boules_min, nb_boules_max) 
    if len(boules_de_feu) < nb_boules: 
        for _ in range(nb_boules): 
            creer_boule_de_feu()
    for boule in boules_de_feu:
        y = boule.ycor() 
        y += -vitesse_boules_de_feu
        boule.sety(y)
         
        if collision(boule, arbre): 
            screen.bgcolor("red") 
            time.sleep(1) 
            screen.bgcolor("white") 
            arbre.goto(0, -250)
        
        if y < -260: 
            boule.clear() 
            boule.hideturtle() 
            boules_de_feu.remove(boule)
            
    screen.update() 
    screen.ontimer(update_game, 50)

screen.listen() 
screen.onkeypress(aller_a_gauche, "Left") 
screen.onkeypress(aller_a_droite, "Right")
afficher_score()

update_game() 
turtle.done()
