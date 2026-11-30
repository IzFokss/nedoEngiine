import pygame as py 


HAUTEUR = 600
LARGEUR = 800
ICON = py.image.load('ressources/icon.svg')

screen = py.display.set_mode((LARGEUR,HAUTEUR))
py.display.set_icon((ICON))



jouer = True

while jouer:
    for event in py.event.get():
        if event.type == py.QUIT:
            py.quit()
