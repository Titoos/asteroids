import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import Player
from powerup import Powerup
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot
from game import Game

def render_message(message: str, screen: pygame.Surface, font: object)->None:
    font = font.render(message, False, pygame.Color('#FFFFFF'))
    screen.blit(font, (SCREEN_WIDTH / 2 -100, SCREEN_HEIGHT / 2))

def waitForKey() -> None:
    while True:
        event = pygame.event.wait()
        if event.type == 768:
            if event.key == pygame.K_RETURN:
                break
def killAllAsteroids (asteroids: list[Asteroid])-> None:
    for asteroid in asteroids:
        asteroid.kill()

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.font.init()
    my_font = pygame.font.SysFont("dejavuserif", 20)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0.0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    powerups = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    Powerup.containers = (powerups, updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidfield = AsteroidField()
    game = Game(player.getLives())
    power_timer = 0 

    while True:
        screen.fill("black")
        dt = clock.tick(FPS) / 1000
        game.render_ui(my_font, screen)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                player.die()
                game.update_lives(player.getLives())
                killAllAsteroids(asteroids)
                 
                if player.getLives() > 0:
                    screen.fill("black")
                    render_message(f"You died. You have {player.getLives()} lives remaining", screen, my_font)
                    pygame.display.flip() 
                    waitForKey()
                else:
                    render_message(f"GAME OVER!", screen, my_font)
                    pygame.display.flip() 
                    waitForKey()
                    sys.exit()
                
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    game.update_score(ASTEROID_MAX_RADIUS)
                    shot.kill()
                    asteroid.split()
                    if len(powerups) < 2 and power_timer > game.get_level() * POWERUP_DELAY:
                        powerup = Powerup(asteroid.position.x, asteroid.position.y)
                        power_timer = 0
                    continue

        for powerup in powerups:
            if powerup and player.collides_with(powerup):
                player.power_up()
                powerup.kill()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)

        for d in drawable:
            d.draw(screen)

        #log_state()
        pygame.display.flip() 
        power_timer += dt

if __name__ == "__main__":
    main()
