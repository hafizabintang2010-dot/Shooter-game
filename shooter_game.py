#Create your own shooter
from pygame import *
from random import randint
mixer.init()
mixer.music.load('space.ogg')
# mixer.music.play()
fire_sound = mixer.Sound('fire.ogg')
font.init()
font2 = font.Font(None, 36)
font1 = font.Font(None, 80)
win = font1.render('YOU WIN!', True, (255, 255, 255))
lose = font1.render('YOU LOSE!', True, (255, 0, 0))
lost = 0 
score = 0 
clock = time.Clock()

display.set_caption("Shooter")
window = display.set_mode((500, 700))
background = transform.scale(image.load("galaxy.jpg"), (500, 700))
fire_sound = mixer.Sound('fire.ogg')
finish = False
run = True

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class player(GameSprite): 
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 10:
            self.rect.x -= self.speed
        if keys [K_RIGHT] and self.rect.x < 480:
            self.rect.x += self.speed
    def fire(self):
        peluru = bullet('bullet.png', self.rect.centerx, self.rect.top , 15, 20, -15)
        bullets.add(peluru)

class enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost 
        if self.rect.y > 700:
            self.rect.x = randint(0, 425)
            self.rect.y = 0
            lost += 1 

class bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()

rocket = player('rocket.png', 400, 500, 50, 100, 2)
monster = sprite.Group()
bullets = sprite.Group()
for i in range (5): 
    ufo = enemy('ufo.png', randint(0, 425), 0, 75, 50, randint(1, 3))
    monster.add(ufo)
while run: 
    for e in event.get():
        if e.type == QUIT: 
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                fire_sound.play()
                rocket.fire()
                
    if not finish:
        window.blit(background, (0,0))
        text_lose = font2.render("Missed:" + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (10,50))
        text_score = font2.render("score:" + str(score), 1, (255, 255, 255))
        window.blit(text_score, (10,70))
        monster.update()
        monster.draw(window)
        rocket.reset()
        rocket.update()
        bullets.update()
        bullets.draw(window)
        collides = sprite.groupcollide(monster, bullets, True, True)
        for c in collides: 
            score = score + 1 
            ufo = enemy('ufo.png', randint(0, 425), 0, 75, 50, randint(1, 3))
            monster.add(ufo) 
        if score >= 5: 
            finish = True 
            window.blit(win, (100, 300))
        if lost >=3 or sprite.spritecollide(rocket, monster, False):
            finish = True 
            window.blit(lose, (100, 300)) 


    display.update()
    clock.tick(60)
