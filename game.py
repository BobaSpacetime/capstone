import pygame
import random
pygame.init()
WIDTH = 650
HEIGHT = 450
screen = pygame.display.set_mode((WIDTH, HEIGHT))
screen.fill("#FFFFFFFF")


colours = ["#E28585", "#D4B87B", "#9EDF97", "#9FCDDB", "#ACACE8", "#E298BC", "#8FCEE4", "#B19CE7", "#F2EEB2", "#C5FCBF", "#A1FBDD", "#ADDAEA"]

while True:
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            pygame.draw.circle(screen, random.choice(colours), pos, 7)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e:
                screen.fill("#ffffff")
        if event.type == pygame.QUIT:
            pygame.quit()
    pygame.display.update()
