import pygame
import random

#initialize pygame
pygame.init()

#custom event ids for color change events
SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOR_CHANGE_EVENT = pygame.USEREVENT + 2

#define basic colors using pygame.Color
#background colors
BLUE = pygame.Color('blue')
LIGHTBLUE = pygame.Color('lightblue')
DARKBLUE = pygame.Color('darkblue')

#sprite colors
YELLOW = pygame.Color('yellow')
MAGENTA = pygame.Color('magenta')
ORANGE = pygame.Color('orange')
WHITE = pygame.Color('white')

#sprite class representing the moving object
class Sprite(pygame.sprite.Sprite):
    
    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1,1]), random.choice([-1,1])]
        
    #method to update the sprites position
    def update(self):
        self.rect.move_ip(self.velocity)
        boundary_hit = False
        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True

        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True
            
        #if a boundary was hit, post events to change colors
        if boundary_hit:
            pygame.event.post(pygame.event.Event(SPRITE_COLOR_CHANGE_EVENT))
            pygame.event.post(pygame.event.Event(BACKGROUND_COLOR_CHANGE_EVENT))
            
    #method to change the sprites color
    def change_color(self):
        self.image.fill(random.choice([YELLOW, MAGENTA, ORANGE, WHITE]))
        

#function to change the background color
def change_background_color():
    global bg_color
    bg_color = random.choice([BLUE, LIGHTBLUE, DARKBLUE])
    
#CREATE a group to hold the sprite
all_sprites_list = pygame.sprite.Group()
#instantiate the sprite
sp1 = Sprite(WHITE, 20, 30)
#randomly position the sprite
sp1.rect.x = random.randint(0, 480)
sp1.rect.y = random.randint(0,370)
#add the spirtes to the group
all_sprites_list.add(sp1)

#create the game window
screen = pygame.display.set_mode((500, 400))
#set the window title
pygame.display.set_caption('Boundary sprite')
#set the background color
bg_color = BLUE
#apply the background color
screen.fill(bg_color)           

#game loop control flag
exit = False
#create the clock object to control frame rate
clock = pygame.time.Clock()


#main game loop
while not exit:
    #event handling loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
            
        elif event.type == SPRITE_COLOR_CHANGE_EVENT:
            sp1.change_color()
            #if the background color change event is triggered, change the background color
            
        elif event.type == BACKGROUND_COLOR_CHANGE_EVENT:
            change_background_color()
            
    #update all sprites
    all_sprites_list.update()
    screen.fill(bg_color)
    all_sprites_list.draw(screen)
    
    #refresh the display
    pygame.display.flip()
    clock.tick(240)
    
#unintialize all pygame modules and close the window
pygame.quit()