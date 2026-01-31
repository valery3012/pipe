from pygame import *

class Sprite:
    def __init__(self,x,y,width,height,color,image = None):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.rect = Rect(x,y,width,height)
        self.image = image

    def draw(self, screen):
        if self.image:
            screen.blit(self.image, (self.rect.x, self.rect.y))
        else: 
            draw.rect(screen, self.color, self.rect)
