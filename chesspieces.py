import pygame as py 


#COLORS

WHITE = (255,255,255)
BLACK = (0,0,0)
BROWN



#CHESS PIECE CLASS

class Chesspieces:
    def__init__(self,color,type,image):
        self.color = color 
        self.type = type
        self.image = pygame.image.load(image)
        self.image = pygame.transform.scale(self.image,(SQAURE_SIZE,SQUARE_SIZE))
        self.has_moved = False