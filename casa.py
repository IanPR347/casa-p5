from clases import *
from typing import List

class Casa(Figura):

    def __init__(self, x, y):
        super().__init__()

        self.posicion.coordX = x
        self.posicion.coordY = y
        self.speed = 5

        self.shapeList: List[ItemShape] = []

       
        # PISO INFERIOR
        
        self.pisoInferior = Rectangulo()
        self.pisoInferior.dimension.base = 300
        self.pisoInferior.dimension.altura = 130
        self.pisoInferior.color = (220, 220, 220)

        
        # PISO SUPERIOR
       
        self.pisoSuperior = Rectangulo()
        self.pisoSuperior.posicion.coordX = 20
        self.pisoSuperior.posicion.coordY = -110
        self.pisoSuperior.dimension.base = 260
        self.pisoSuperior.dimension.altura = 110
        self.pisoSuperior.color = (235, 235, 235)

        
        # TECHO SUPERIOR
        
        self.techoSuperior = Rectangulo()
        self.techoSuperior.posicion.coordX = -20
        self.techoSuperior.posicion.coordY = -200
        self.techoSuperior.dimension.base = 340
        self.techoSuperior.dimension.altura = 90
        self.techoSuperior.color = (120, 130, 140)

      
        # TECHO INFERIOR
        
        self.techoInferior = Rectangulo()
        self.techoInferior.posicion.coordX = -10
        self.techoInferior.posicion.coordY = -80
        self.techoInferior.dimension.base = 320
        self.techoInferior.dimension.altura = 80
        self.techoInferior.color = (140, 150, 160)

       
        # PUERTA
        
        self.puerta = Rectangulo()
        self.puerta.posicion.coordX = 125
        self.puerta.posicion.coordY = 40
        self.puerta.dimension.base = 50
        self.puerta.dimension.altura = 90
        self.puerta.color = (150, 75, 0)

       
        # VENTANAS (6)
       
        self.ventanas = []

        posiciones_ventanas = [
            (40, 20), (200, 20),     
            (40, -80), (110, -80), (180, -80), (250, -80)  
        ]

        for (xv, yv) in posiciones_ventanas:
            ventana = Rectangulo()
            ventana.posicion.coordX = xv
            ventana.posicion.coordY = yv
            ventana.dimension.base = 45
            ventana.dimension.altura = 45
            ventana.color = (120, 200, 255)
            self.ventanas.append(ventana)

   
        # CHIMENEA
     
        self.chimenea = Rectangulo()
        self.chimenea.posicion.coordX = 230
        self.chimenea.posicion.coordY = -250
        self.chimenea.dimension.base = 40
        self.chimenea.dimension.altura = 70
        self.chimenea.color = (160, 80, 60)

    
        # BASE INFERIOR
      
        self.base = Rectangulo()
        self.base.posicion.coordX = -20
        self.base.posicion.coordY = 130
        self.base.dimension.base = 340
        self.base.dimension.altura = 30
        self.base.color = (170, 90, 70)

        
        self.shapeList = [
            self.pisoInferior,
            self.pisoSuperior,
            self.techoSuperior,
            self.techoInferior,
            self.puerta,
            self.chimenea,
            self.base
        ]

        self.shapeList.extend(self.ventanas)

 
    # MOVIMIENTO
  
    def moverIzquierda(self):
        self.posicion.coordX -= self.speed

    def moverDerecha(self):
        self.posicion.coordX += self.speed

    def moverArriba(self):
        self.posicion.coordY -= self.speed

    def moverAbajo(self):
        self.posicion.coordY += self.speed