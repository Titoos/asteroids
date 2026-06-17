import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event

class Powerup(CircleShape):


    def __init__(self, x: int, y: int) -> None:
        super().__init__(x, y, 20)
        self.__frame = 0

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)
        pygame.draw.circle(screen,"white",self.position,self.radius-5,LINE_WIDTH)

    def update(self, dt: float) -> None:
        if int(self.__frame) % 2 == 0: 
            self.radius += self.radius * dt / 2
        else: 
            self.radius -= self.radius * dt / 2
        self.__frame += dt
