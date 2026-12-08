# On va manipuler des pixels représentés par un copule (position, couleur) où
#position est un couple (abscisse, ordonnée)
# couleur est un quadruplet (rouge,vert,bleu,intensité_lumineuse)

#1 définir 4 pixel que l'on utilisera par la suite pour tester notre code.



#2
def a_gauche(pixel1, pixel2):
    # décide si pixel1 a une abscisse plus faible que pixel2
    pass

#3

def le_plus_bas(pixel1,pixel2):
    #renvois le pixel d'ordonnée la plus faible
    pass


#4
def le_plus_bas_de_tous(tuple_pixel):
    #renvois le pixel le plus bas de tous les pixels contenu dans le tuple de pixel tuple_pixel
    pass


#5 Ici une fonction intermédiaire serait peut être une bonne idée
def assombris(pixel):
    # divise par 2 la l'intensité lumineuse du pixel
    pass

def max_lumi(pixel):
    # mets l'intensité lumineuse du pixel à 255
    pass

#6 testez vos fonctions


#7 Niveaux de gris
#on veux passer les pixels en niveau de gris. Ainsi, la couleur sera représenté par un couple (niveau_de_gris, intensité_lumineuse)

def vers_gris(pixel_couleur):
    #prends un pixel multicolore et renvois un pixel en niveau de gris où le niveau de gris est 
    # la moyenne du niveau de rouge, vert et bleu
    pass

#8 ardu anti aliasing
# on veux que 2 pixel dont la position diffère de n (écart en ordonnée + écart en abscisse) ait une couleur
# qui diffère d'au plus 2n (écart de niveau_de_gris + écart d'intensité_lumineuse)
# une paire de pixel respectant cette propriété sont dis lisse

def distance(pixel1,pixel2):
    #renvois la distance entre les pixels 1 et 2
    pass


def ecart_couleur(pixel1,pixel2):
    #renvois l'écart de couleur entre les pixels 1 et 2
    pass

def lisse(pixel1,pixel2):
    #change les couleurs de 2 pixels de manière à ce qu'ils soit lisse en rapprochant les couleurs des 2 pixels juste assez.
    pass

def lisse_tuple(tuple_pixel):
    #lisse les couleurs des pixels jusqu'à toutes les paires de pixels soient lisses.

#9 testez vos fonctions et utilisez les.