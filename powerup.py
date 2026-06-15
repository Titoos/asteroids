import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event

class Powerup(CircleShape):

    def __init__(self, x: int, y: int) -> None:
        super().__init__(x, y, 20)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)
        pygame.draw.circle(screen,"white",self.position,self.radius-5,LINE_WIDTH)


