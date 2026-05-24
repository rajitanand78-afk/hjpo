import pygame 
import random
pygame.init()
SCCE=pygame.USEREVENT+1
BCCE=pygame.USEREVENT+2
BLUE=pygame.Color("blue")
LIGHTBLUE=pygame.Color("lightblue")
DARKBLUE=pygame.Color("darkblue")
YELLOW=pygame.Color("yellow")
MAGENTA=pygame.Color("magenta")
ORANGE=pygame.Color("orange")
WHITE=pygame.Color("white")
class sprite(pygame.sprite.Sprite):
    def __init__(self,color,height,width):
        super().__init__()
        self.image=pygame.Surface([width,height])
        self.image.fill(color)
        self.rect=self.image.get_rect()
        self.velocity=[random.choice([-1,1]),random.choice([-1,1])]
    def update(self):
        self.rect.move_ip(self.velocity)
        bh=False
        if self.rect.left<=0 or self.rect.right>=500:
            self.velocity[0]=-self.velocity[0]
            bh=True
        if self.rect.top <= 0 or self.rect.bottom >=400:
            self.velocity[1]=-self.velocity[1]
            bh=True
        if bh:
            pygame.event.post(pygame.event.Event(SCCE))
            pygame.event.post(pygame.event.Event(BCCE))
    def change_color(self):
        self.image.fill(random.choice([YELLOW,MAGENTA,ORANGE,WHITE]))
def change_bg():
    global bg_color
    bg_color=random.choice([BLUE,LIGHTBLUE,DARKBLUE])
asl=pygame.sprite.Group()
sp1=sprite(WHITE,20,30)
sp1.rect.x=random.randint(0,480)
sp1.rect.y=random.randint(0,370)
sp2=sprite(YELLOW,20,30)
sp2.rect.x=random.randint(0,480)
sp2.rect.y=random.randint(0,370)
asl.add(sp1,sp2)
screen=pygame.display.set_mode((500,400))
pygame.display.set_caption("BOUNDRY SPRITE")
bg_color=BLUE
screen.fill(bg_color)
exit=False
clock=pygame.time.Clock()
while not exit:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            exit=True
        elif event.type==SCCE:
            sp1.change_color()
        elif event.type==BCCE:
            change_bg()
    asl.update()
    screen.fill(bg_color)
    asl.draw(screen)
    pygame.display.flip()
    clock.tick(240)
pygame.quit()                