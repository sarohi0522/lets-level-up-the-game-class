import pygame

pygame.init()

screenwidth, screenheight = 500, 400
screen = pygame.display.set_mode((screenwidth, screenheight))
pygame.display.set_caption("Sprite Collision")

done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    pygame.display.flip()


