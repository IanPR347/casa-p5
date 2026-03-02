from p5 import *
from casa import Casa

casa = None

def setup():
    global casa
    size(800, 600)
    casa = Casa(200, 300)

def draw():
    global casa
    background(240)
    casa.dibujar()

def key_pressed():
    global casa
    if key == 'a':
        casa.moverIzquierda()
    if key == 'd':
        casa.moverDerecha()
    if key == 'w':
        casa.moverArriba()
    if key == 's':
        casa.moverAbajo()

run()