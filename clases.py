from p5 import *
from dataclasses import dataclass


# CLASE BORDE

class Borde:
    def __init__(self, color=(0,0,0), grosor=2):
        self._color = color
        self._grosor = grosor

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, value):
        self._color = value

    @property
    def grosor(self):
        return self._grosor

    @grosor.setter
    def grosor(self, value):
        self._grosor = value



# CLASE POSICION

class Posicion:
    def __init__(self, coordX=0, coordY=0):
        self._coordX = coordX
        self._coordY = coordY

    @property
    def coordX(self):
        return self._coordX

    @coordX.setter
    def coordX(self, value):
        self._coordX = value

    @property
    def coordY(self):
        return self._coordY

    @coordY.setter
    def coordY(self, value):
        self._coordY = value



# CLASE DIMENSION

class Dimension:
    def __init__(self, base=100, altura=100):
        self._base = base
        self._altura = altura

    @property
    def base(self):
        return self._base

    @base.setter
    def base(self, value):
        self._base = value

    @property
    def altura(self):
        return self._altura

    @altura.setter
    def altura(self, value):
        self._altura = value



# CLASE FIGURA

class Figura:
    def __init__(self,
                 borde=None,
                 posicion=None,
                 dimension=None,
                 color=(255,255,255),
                 speed=5,
                 escala=1):

        self._borde = borde if borde else Borde()
        self._posicion = posicion if posicion else Posicion()
        self._dimension = dimension if dimension else Dimension()
        self._color = color
        self._speed = speed
        self._escala = escala

        
        self.shapeList = []

    @property
    def borde(self):
        return self._borde

    @property
    def posicion(self):
        return self._posicion

    @property
    def dimension(self):
        return self._dimension

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, value):
        self._color = value

    @property
    def escala(self):
        return self._escala

    
    #  DIBUJO
    
    def dibujar(self):

        push_matrix()
        translate(self.posicion.coordX, self.posicion.coordY)

        for shape in self.shapeList:
            shape.dibujar(offsetX=0, offsetY=0)

        pop_matrix()



# RECTANGULO

class Rectangulo(Figura):

    def dibujar(self, x=None, y=None, offsetX=0, offsetY=0):

        origenX = self.posicion.coordX + offsetX
        origenY = self.posicion.coordY + offsetY

        base = self.dimension.base * self._escala
        altura = self.dimension.altura * self._escala

        stroke(*self.borde.color)
        stroke_weight(self.borde.grosor)
        fill(*self.color)
        rect(origenX, origenY, base, altura)



# ELIPSE

class Elipse(Figura):

    def dibujar(self, x=None, y=None):

        origenX = x if x is not None else self.posicion.coordX
        origenY = y if y is not None else self.posicion.coordY

        base = self.dimension.base * self._escala
        altura = self.dimension.altura * self._escala

        stroke(*self.borde.color)
        stroke_weight(self.borde.grosor)
        fill(*self.color)
        ellipse(origenX, origenY, base, altura)



# ITEMSHAPE

@dataclass
class ItemShape:
    shape: Figura
    name: str