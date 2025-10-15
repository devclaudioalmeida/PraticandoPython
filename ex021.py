"""Crie um algorítmo que abra e reproduza
 um arquivo de áudio em MP3"""

import pygame
from pygame.examples.music_drop_fade import music_can_seek

pygame.init()
pygame.mixer.music.load('ex021.mp3')
pygame.mixer.music.play()
pygame.event.wait()