from turtle import *

def triangle1(a):
    up()
    goto(-100,-100)
    down()
    for i in range (0,3):
        forward(a)
        left(120)

def triangle2(a):
    up()
    goto(-100,-100)
    down()
    for i in range (0,3):
        forward(a)
        right(120)
        

triangle1(90)
triangle2(90)


