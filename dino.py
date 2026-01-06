# dino game using pygame

import pygame
import random

pygame.init()
width = 1100
height = 600
screen = pygame.display.set_mode((width, height))

# images used:
running = [pygame.image.load("assets/Dino/DinoRun1.png"), pygame.image.load("assets/Dino/DinoRun2.png")]
ducking = [pygame.image.load("assets/Dino/DinoDuck1.png"), pygame.image.load("assets/Dino/DinoDuck2.png")]
jumping = pygame.image.load("assets/Dino/DinoJump.png")
dino_start = pygame.image.load("assets/Dino/DinoStart.png")
dino_dead = pygame.image.load("assets/Dino/DinoDead.png")
big_cactus = [pygame.image.load("assets/Cactus/LargeCactus1.png"),pygame.image.load("assets/Cactus/LargeCactus2.png"), pygame.image.load("assets/Cactus/LargeCactus3.png")]
small_cactus = [pygame.image.load("assets/Cactus/SmallCactus1.png"), pygame.image.load("assets/Cactus/SmallCactus2.png"), pygame.image.load("assets/Cactus/SmallCactus3.png")]
birds = [pygame.image.load("assets/Bird/Bird1.png"), pygame.image.load("assets/Bird/Bird2.png")]
cloud_img = pygame.image.load("assets/Other/Cloud.png")
game_end = pygame.image.load("assets/Other/GameOver.png")
reset = pygame.image.load("assets/Other/Reset.png")
track = pygame.image.load("assets/Other/Track.png")


# creating the dinosaur class
class Dinosaur:
    # dino standing still postion:
    x_pos = 80
    y_pos = 310
    ground_y_pos = 310
    y_pos_duck = 340
    vely = 8.5
    def __init__(self):
        self.jump_img = jumping
        self.run_img = running
        self.duck_img = ducking
        self.image = self.run_img[0]
        self.dino_rect = self.image.get_rect()
        self.dino_rect.x = self.x_pos
        self.dino_rect.y = self.y_pos
        self.stepindex = 0
        self.jump_vel = self.vely
        self.jump = False
        self.duck = False
        self.run = False
        self.stepindex = 0

    def update(self, user_input):
        if self.run:
            self.running()
        if self.jump:
            self.jumping()
        if self.duck:
            self.ducking()
        
        if self.stepindex >= 10:
            self.stepindex = 0

        if user_input[pygame.K_UP] and not self.jump:
            self.jump = True
            self.duck = False
            self.run = False
        elif user_input[pygame.K_DOWN] and not self.jump:
            self.jump = False
            self.duck = True
            self.run = False
        elif not (user_input[pygame.K_DOWN] or self.jump):
            self.jump = False
            self.duck = False
            self.run = True
            
    def running(self):
        self.image = self.run_img[self.stepindex//5]
        self.dino_rect = self.image.get_rect()
        self.dino_rect.x = self.x_pos
        self.dino_rect.y = self.y_pos
        self.stepindex += 1

    def jumping(self):
        self.image = self.jump_img
        
        # if self.jump:
        #     self.dino_rect.y -= self.vely * 4
        #     self.vely -= 0.8
        if self.jump:
            self.dino_rect.y -= self.jump_vel * 4
            self.jump_vel -= 0.8
        if self.jump_vel <= -self.vely:
            #self.dino_rect.y = self.ground_y_pos
            self.jump_vel = self.vely
            self.jump = False

    def ducking(self):
        self.image = self.duck_img[self.stepindex//5]
        self.dino_rect = self.image.get_rect()
        self.dino_rect.x = self.x_pos
        self.dino_rect.y = self.y_pos_duck
        self.stepindex += 1

    def draw(self, screen):
        screen.blit(self.image, (self.dino_rect.x, self.dino_rect.y))


class Cloud:
    def __init__(self):
        self.x = width + random.randint(800, 1000)
        self.y = random.randint(50, 100)
        self.image = cloud_img
        self.width = self.image.get_width()

    def update(self):
        self.x -= game_speed
        if self.x < -self.width: 
            self.x = width + random.randint(2500, 3000)
            self.y = random.randint(50, 100)

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))


class Obstacle:
    def __init__(self, image, type):
        self.image = image
        self.type = type
        self.rect = self.image[self.type].get_rect()
        self.rect.x = width

    def draw(self, screen):
        screen.blit(self.image[self.type], self.rect)

    def update(self):
        self.rect.x -= game_speed
        if self.rect.x < -self.rect.width:
            obstacles.pop()


class SmallCactus(Obstacle):
    def __init__(self, image):
        self.type = random.randint(0,2)
        super().__init__(image, self.type)
        self.rect.y = 325


class Bird(Obstacle):
    def __init__(self, image):
        self.type = 0
        super().__init__(image, self.type)
        self.rect.y = 250
        self.index = 0
    def draw(self, screen):
        if self.index >= 9:
            self.index = 0
        screen.blit(birds[self.index//5], self.rect)
        self.index += 1


class BigCactus(Obstacle):
    def __init__(self, image):
        self.type = random.randint(0,2)
        super().__init__(image, self.type)
        self.rect.y = 300

def main ():
    global game_speed, bg_pos_x, bg_pos_y, score, obstacles
    bg_pos_x = 0
    bg_pos_y = 380
    run = True
    clock = pygame.time.Clock()
    cloud = Cloud()
    player = Dinosaur()
    game_speed = 14
    score = 0
    obstacles = []
    font = pygame.font.SysFont("Segoe", 40)
    death_count = 0

    def points():
        global score, game_speed
        score += 1
        if score % 100 == 0:
            game_speed += 1

        show_score = font.render("Score: " + str(score), True, (0,0,0))
        score_rect = show_score.get_rect()
        score_rect.center = (1000, 40)
        screen.blit(show_score, score_rect)

    def background():
        global bg_pos_x
        global bg_pos_y
        bg_width = track.get_width()
        screen.blit(track, (bg_pos_x, bg_pos_y))
        screen.blit(track, (bg_width + bg_pos_x, bg_pos_y))
        if bg_pos_x <= -bg_width:
            screen.blit(track, (bg_width + bg_pos_x, bg_pos_y))
            bg_pos_x = 0
        bg_pos_x -= game_speed

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        screen.fill((255, 255, 255))
        user_input = pygame.key.get_pressed()

        background()
        points()

        if len(obstacles) == 0:
            if random.randint(0,2) == 0:
                obstacles.append(SmallCactus(small_cactus))
            elif random.randint(0,2) == 1:
                obstacles.append(BigCactus(big_cactus))
            elif random.randint(0,2) == 2:
                obstacles.append(Bird(birds))
        
        for obstacle in obstacles:
            obstacle.draw(screen)
            obstacle.update()
            if player.dino_rect.colliderect(obstacle.rect):
                pygame.time.delay(3000)
                death_count += 1
                menu(death_count)

        player.draw(screen)
        player.update(user_input)

        cloud.draw(screen)
        cloud.update()

        clock.tick(30)
        pygame.display.update()

def menu(death_count):
    global score
    run = True
    font = pygame.font.SysFont("Segoe", 40)
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                main()
        screen.fill((255,255,255))
        if death_count == 0:
            text = font.render("Press any key to start", True, (0,0,0))
        elif death_count > 0:
            text = font.render("Press any key to start", True, (0,0,0))
            show_score = font.render("Your score:" + str(score), True, (0,0,0))
            score_rect = show_score.get_rect()
            score_rect.center = (width // 2, height // 2 + 50)
            screen.blit(show_score, score_rect)
        text_rect = text.get_rect()
        text_rect.center = (width // 2, height // 2)
        screen.blit(text, text_rect)
        screen.blit(running[0], (width // 2 - 20, height // 2 - 140))
        

        pygame.display.update()

menu(death_count=0)