from fonct_pour_dessin import *

def france():
    print (rectangle( -100, 0, 300, 200, coul= 'black', fond= 'white'))
    print (rectangle( -100, 0, 100, 200, coul= 'black', fond= 'blue'))
    print (rectangle( 100, 0, 100, 200, coul= 'black', fond= 'red'))
    
print (france())

def belgium():
    print (rectangle( -100, 0, 300, 200, coul= 'black', fond= 'black'))
    print (rectangle( -100, 0, 100, 200, coul= 'black', fond= 'yellow'))
    print (rectangle( 100, 0, 100, 200, coul= 'black', fond= 'red'))
    
print (belgium())

def japan():
    print (rectangle( -100, 0, 300, 200, coul= 'black', fond= 'white'))
    print (cercle( 50, -100, 70, coul= 'black', fond= 'red'))
    
print (japan())