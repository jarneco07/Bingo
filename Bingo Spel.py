# -*- coding: utf-8 -*-
"""
Created on Mon Sep 29 09:07:52 2025

@author: jarne
"""

import pygame
from sys import exit

pygame.init()

screen = pygame.display.set_mode()
bg = pygame.image.load(':/bg.jpg').convert()

# while True:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             pygame.quit()
#             exit()
            
#         if event.type == pygame.KEYDOWN:
#             if event.key == pygame.K_ESCAPE:
#                 pygame.quit()
#                 exit()
#     screen.blit(bg, (0,0))
    
#     pygame.display.update()

