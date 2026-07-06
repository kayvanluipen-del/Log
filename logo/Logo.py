import pygame

pygame.init()

pygame.Font.init()
screen = pygame.display.set_mode((600,600))
screen.fill((255,255,255))

pygame.display.update()
TITLE = "Logo"

Subway_surfer_Images = pygame.image.load("Images","Subway_surfer.png")
Ludo_Images = pygame.image.load("Images","Ludo.png")
Tempel_run_Images = pygame.image.load("Images","Tempel_run.png")
Candy_crush_Images = pygame.image.load("Images","Candy_crush.png")

screen.blit(Subway_surfer_Images,(150,150))
screen.blit(Subway_surfer_Images,(150,150))



















pygame()
