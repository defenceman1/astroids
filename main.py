import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    # Initializing the game
    pygame.init()
    # Clock for game time
    clock = pygame.time.Clock()
    dt = 0
    # Setting up the display with the dimentions from constants.py
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while True:
        # Checking if the player has quit the game
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        # Calling the logging funcion
        log_state()
        # Clearing the screen
        screen.fill("black")
        # Drawing the display
        pygame.display.flip()
        # dt = loop duration in seconds
        dt = clock.tick(60)/1000


if __name__ == "__main__":
    main()
