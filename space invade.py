import pygame
import os


pygame.font.init()
pygame.mixer.init()
WIDTH = 900
HEIGHT = 500

WIN = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Space invaders")
WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255,0,0)
YELLOW = (255,255,0)

Border = pygame.Rect(WIDTH//2 - 5,0,10,HEIGHT)
HEALTHFONT = pygame.font.SysFont("comicsans",40)
WINNERFONT = pygame.font.SysFont("comicsans",100)


FPS = 60
VEL = 5
BULLET_VEL = 7 
MAX_BULLETS = 3
SPACESHIP_WIDTH,SPACESHIP_HEIGHT = 50,40
YELLOW_HIT = pygame.USEREVENT + 1
RED_HIT = pygame.USEREVENT + 2

YELLOW_IMAGE = pygame.image.load(os.path.join("Assets","PlayerRocketyellow.png"))
YELLOW_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(YELLOW_IMAGE,(SPACESHIP_WIDTH,SPACESHIP_HEIGHT)),90)

RED_IMAGE = pygame.image.load(os.path.join("Assets","PlayerRocketred.png"))
RED_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(RED_IMAGE,(SPACESHIP_WIDTH,SPACESHIP_HEIGHT)),90)

SPACE_IMAGE = pygame.image.load(os.path.join("Assets","Space.png"))
SPACE = pygame.transform.scale(SPACE_IMAGE,(WIDTH,HEIGHT))



