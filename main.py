import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player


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
        player.update(dt)
        # Drawing the display
        player.draw(screen)
        pygame.display.flip()
        # dt = loop duration in seconds
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
