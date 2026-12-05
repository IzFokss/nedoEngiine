<<<<<<< HEAD
import pygame as py
import sys

# IMAGE
ICON = py.image.load('ressources/icon.png')

# COULEURS
BLANC = (255, 255, 255)
NOIR = (0, 0, 0)
MARRON = (139, 69, 19)
JAUNE = (255, 255, 0)
theme_BLEU_BANC = ((218, 223, 226), (139, 160, 171))
theme_MARRON_BEIGE = ((235, 213, 179), (179, 136, 100))

# TAILLE
HAUTEUR = 1000
LARGEUR = 1400
TAILLE_CASE = 100

scr = py.display.set_mode((LARGEUR, HAUTEUR))
py.display.set_icon(ICON)
scr.fill(BLANC)


def dessiner_echiquier(fenetre):
    for ligne in range(1, 9):
        for colonne in range(1, 9):
            py.draw.rect(fenetre,
                         theme_BLEU_BANC[0] if (ligne + colonne) % 2 == 0 else theme_BLEU_BANC[1],
                         (100 * colonne, 100 * ligne, TAILLE_CASE, TAILLE_CASE))

    py.display.flip()

# CHESS PIECE CLASS
class Chesspieces:
    def __init__(self, color, categorie, image):
        self.color = color
        self.categorie = categorie
        self.image = py.image.load(image)
        self.image = py.transform.scale(self.image, (TAILLE_CASE, TAILLE_CASE))
        self.has_moved = False



board = [[None for _ in range(8)] for _ in range(8) ]

jouer = True

while jouer:
    for event in py.event.get():
        if event.type == py.QUIT:
            py.quit()
            sys.exit()
    dessiner_echiquier(scr)

    py.display.update()

#Ceci est un test
=======
import pygame as py
import sys

# IMAGE
ICON = py.image.load('ressources/icon.png')

# COULEURS
BLANC = (255, 255, 255)
NOIR = (0, 0, 0)
MARRON = (139, 69, 19)
JAUNE = (255, 255, 0)
theme_BLEU_BANC = ((218, 223, 226), (139, 160, 171))
theme_MARRON_BEIGE = ((235, 213, 179), (179, 136, 100))

# TAILLE
HAUTEUR = 1000
LARGEUR = 1400
TAILLE_CASE = 100

scr = py.display.set_mode((LARGEUR, HAUTEUR))
py.display.set_icon(ICON)
scr.fill(BLANC)


def dessiner_echiquier(fenetre):
    for ligne in range(1, 9):
        for colonne in range(1, 9):
            py.draw.rect(fenetre,
                         theme_BLEU_BANC[0] if (ligne + colonne) % 2 == 0 else theme_BLEU_BANC[1],
                         (100 * colonne, 100 * ligne, TAILLE_CASE, TAILLE_CASE))

    py.display.flip()

# CHESS PIECE CLASS
class Chesspieces:
    def __init__(self, color, categorie, image):
        self.color = color
        self.categorie = categorie
        self.image = py.image.load(image)
        self.image = py.transform.scale(self.image, (TAILLE_CASE, TAILLE_CASE))
        self.has_moved = False



board = [[None for _ in range(8)] for _ in range(8) ]

jouer = True

while jouer:
    for event in py.event.get():
        if event.type == py.QUIT:
            py.quit()
            sys.exit()
    dessiner_echiquier(scr)

    py.display.update()


>>>>>>> 155f48660b6a3b8c0cce389414092b73db5a5b87
