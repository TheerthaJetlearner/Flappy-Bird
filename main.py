import pygame
from pygame.locals import *

pygame.init()

clock = pygame.time.Clock()
fps = 60

screen_width = 864
screen_height = 936

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Flappy Bird')

ground_scroll = 0
scroll_speed = 4

bg = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Flappy Bird/images/background.png")
ground = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Flappy Bird/images/ground.png")

run = True
while run:
    
     clock.tick(fps)
     screen.blit(bg, (0,0))
     screen.blit(ground, (ground_scroll,786))
     ground_scroll -= scroll_speed
     if abs(ground_scroll) > 35: #abs = absolute and turns a negative number into a whole number eg. -35 = 35
         ground_scroll = 0

     for event in pygame.event.get():
             if event.type == pygame.quit():
                run = false

     pygame.display.update()
    
pygame.quit()
