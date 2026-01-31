from SpriteClass import Sprite

class Pipe(Sprite):
    def move(self):
        self.rect.x -= 5
        