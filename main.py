import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    # Initializing the game
    pygame.init()
    # Clock for game time
    clock = pygame.time.Clock()
    dt = 0
    # Setting up the display with the dimentions from constants.py and the title
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")
    # Groups for easier management and adding classes to it
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    shots = pygame.sprite.Group()
    Shot.containers = (updatable, drawable, shots)
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = updatable
    asteroidfield = AsteroidField()
    # Creating an instance of Player
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    while True:
        # Checking if the player has quit the game
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        # Calling the logging funcion
        log_state()
        # Clearing the screen
        screen.fill("black")
        # Updating the player position
        updatable.update(dt)
        # Checking collitions
        for ast in asteroids:
            if ast.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for ast in asteroids:
            for shot in shots:
                if ast.collides_with(shot):
                    log_event("asteroid_shot")
                    ast.split()
                    shot.kill()
        # Drawing the display
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()
        # dt = loop duration in seconds
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
