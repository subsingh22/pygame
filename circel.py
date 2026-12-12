import pygame
pygame.init()
screen = pygame.display.set_mode((300,300))
done = True
while done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            doen = False
    pygame.draw.circle(screen,(255,0,0),(50,50),40)
    pygame.draw.circle(screen,(255,0,0),(150,150),40,3)
    pygame.display.flip()
    

