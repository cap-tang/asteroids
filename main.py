import pygame
import sys
from asteroidfield import AsteroidField
from player import Player
from constants import *
from asteroid import Asteroid
from shots import Shot

def main():
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group() 
    shots = pygame.sprite.Group()
    Player.containers = (updatable,drawable)
    Asteroid.containers = (updatable,drawable,asteroids)
    AsteroidField.containers = (updatable,)
    Shot.containers = (updatable,drawable,shots)
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print("Starting Asteroids!")
    clock = pygame.time.Clock()
    dt = 0
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    ship = Player(x,y)
    asteroid_field = AsteroidField()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        dt = clock.tick(60) / 1000

        updatable.update(dt)
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collisions(shot) is True:
                    asteroid.split()
                    shot.kill()
            if asteroid.collisions(ship) is True:
                sys.exit()

        
        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()

if __name__ == "__main__":
    main()
