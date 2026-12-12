import pygame
pygame.init()
screen = pygame.display.set_mode((200,300))
done = True
while done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = False
    pygame.draw.rect(screen,(0,255,0),pygame.Rect(60,60,80,60))
    pygame.display.flip()

