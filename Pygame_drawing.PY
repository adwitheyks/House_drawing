import pygame


pygame.init()

WIDTH = 400
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH,HEIGHT))

GREEN = (0,255,0)
WHITE = (255,255,255)
RED = (255,0,0)
BROWN = (150,75,0)
LIGTH_BLUE = (173,216,230)
YELLOW = (255,255,0)
BLACK = (0,0,0)

screen.fill(LIGTH_BLUE)

pygame.draw.rect(screen,RED,(100,100,100,100))
pygame.draw.polygon(screen,BROWN,[(100,100),(150,50),(200,100)])
pygame.draw.rect(screen,BROWN,(125,150,50,50))
pygame.draw.rect(screen,GREEN,(0,200,400,200))
pygame.draw.rect(screen,YELLOW,(115,125,20,20))
pygame.draw.rect(screen,YELLOW,(165,125,20,20))
pygame.draw.rect(screen,BROWN,(250,125,20,75))
pygame.draw.circle(screen,GREEN,(260,125),25)
pygame.draw.rect(screen,BLACK,(125,200,50,200))
pygame.draw.rect(screen,WHITE,(148,200,4,200))


pygame.display.flip()
pygame.time.wait(5000)