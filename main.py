import pygame 
from constants import *  
from logger import log_state
from circleshape import CircleShape
def main():
    pygame.init()
    game_clock = pygame.time.Clock()
    dt = 0
    FPS = 60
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
        time_passed = game_clock.tick(FPS)
        dt = time_passed / 1000.0  # Convert milliseconds to seconds
        # print(dt)
    print(f"Starting Asteroids with pygame version: {version}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
