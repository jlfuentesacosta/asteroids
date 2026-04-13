import sys
import pygame
import asteroid
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame with version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable)

    running = True
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroidfield = AsteroidField()

    while running:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        for p in drawable:
            p.draw(screen)

        updatable.update(dt)
        
        for a in asteroids:

            # Check if asteroid collides with shot
            for shot in shots:
                if a.collides_with(shot):
                    log_event("asteroid_shot")
                    a.split()

            # Check if player dies
            if player.collides_with(a):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
                


        # Last thing in the while loop
        pygame.display.flip()


        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
