import pygame 
from constants import *  
from logger import log_state

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    version = pygame.version.ver
    while True:
        log_state()
        for event in pygame.event.get():
            screen.fill("black")
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        

        # Game logic and rendering would go here

        pygame.display.flip()
    print(f"Starting Asteroids with pygame version: {version}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
