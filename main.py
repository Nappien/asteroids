import pygame
import constants
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot
from player import Player
from logger import log_state
from logger import log_event
import sys

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    x = constants.SCREEN_WIDTH / 2
    y = constants.SCREEN_HEIGHT / 2
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    asteroidfield = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)
    player = Player(x,y)
    asteroid_field = AsteroidField()
    
    print("Starting Asteroids with pygame version: %s" %  pygame.version.ver)
    print("Screen width: %s" %  constants.SCREEN_WIDTH)
    print("Screen height: %s" %  constants.SCREEN_HEIGHT)
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for i in asteroids:
            if i.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for j in shots:
                if j.collides_with(i):
                    log_event("asteroid_shot")
                    j.kill()
                    i.split()
        for i in drawable:
            i.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)/1000
        

if __name__ == "__main__":
    main()
