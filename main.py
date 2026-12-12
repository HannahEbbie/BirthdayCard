
import pygame
import random
import time

# Initialise Settings
pygame.init()

WIDTH = 700
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("HAPPY BIRTHDAY!!")

# Setting the colours 
GOLD = (255,223,0)
BROWN = (111,78,55)
PINK = (248,200,220)
GREEN = (34,139,34)
BLUE = (50,255,255)
PURPLE = (150,80,200)

# Set the font 
font = pygame.font.SysFont("Ariel", 24, bold = True)
message = pygame.font.SysFont("Cavolini",20)
small = pygame.font.SysFont("Ariel",14)

clock = pygame.time.Clock()
start_time = time.time()
animation_time = 0

# Balloons
balloon = []
for i in range(100):
    balloon.append([random.randint(50,750),random.randint(350,580),random.randint(1,3)])
# Confetti
confetti = []
for i in range(100):
    confetti.append([random.randint(0,WIDTH),random.randint(0,HEIGHT),random.choice([PINK,BLUE,GREEN,PURPLE])])

