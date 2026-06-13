import pygame
from circleshape import CircleShape
from shot import Shot
from constants import *

class Player(CircleShape):

    def __init__(self, x: int, y: int) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation= 0
        self.shot_cd = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen: pygame.Surface) -> None:
        triangle = self.triangle()
        pygame.draw.polygon(screen,"white",triangle,LINE_WIDTH)

    def rotate(self, dt: float) -> None:
        self.rotation += dt * PLAYER_TURN_SPEED

    def move(self, dt: float) -> None:
        unit_vector = pygame.Vector2(0,1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector
        if self.position[0] > SCREEN_WIDTH:
            self.position[0] = 0
        if self.position[0] < 0:
            self.position[0] = SCREEN_WIDTH
        if self.position[1] > SCREEN_HEIGHT:
            self.position[1] = 0
        if self.position[1] < 0:
            self.position[1] = SCREEN_HEIGHT

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rotate(-dt) 
        if keys[pygame.K_d]:
            self.rotate(dt) 
        if keys[pygame.K_w]:
            self.move(dt) 
        if keys[pygame.K_s]:
            self.move(-dt) 
        if keys[pygame.K_SPACE]:
            if self.shot_cd > 0:
                pass
            else: 
                self.shoot()
                self.shot_cd = PLAYER_SHOOT_COOLDOWN_SECONDS
        self.shot_cd -= dt

    def shoot(self) -> None:
        x = self.position[0]
        y = self.position[1]
        shot = Shot(x, y)
        shot.velocity = pygame.Vector2(0,1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
        
        
