import pygame as py 
import sys
from test import CREATE_CHESSBOARD

#IMAGE
ICON = py.image.load('ressources/icon.svg')

#COULEURS
BLANC = (255,255,255)
NOIR = (0,0,0)
MARRON = (139,69,19)
JAUNE = (255,255,0)


#TAILLE
HAUTEUR = 800
LARGEUR = 800
TAILLE_CASE = 100 

screen = py.display.set_mode((LARGEUR,HAUTEUR))
py.display.set_icon((ICON))
screen.fill(BLANC)


jouer = True

while jouer:
    for event in py.event.get():
        if event.type == py.QUIT:
            py.quit()
            sys.quit()

    CREATE_CHESSBOARD(LARGEUR, HAUTEUR, screen)

    py.display.update()




"""#CHESS PIECE CLASS
class Chesspieces:
    def__init__(self,color,type,image):
        self.color = color 
        self.type = type
        self.image = py.image.load(image)
        self.image = py.transform.scale(self.image,(SQAURE_SIZE,SQUARE_SIZE))
        self.has_moved = False"""