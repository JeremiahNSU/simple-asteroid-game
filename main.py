import pygame 
from constants import *  
from logger import log_state
from circleshape import CircleShape
from player import Player
def main():
    pygame.init()
    game_clock = pygame.time.Clock()
    dt = 0
    FPS = 60
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    version = pygame.version.ver
    Player_1 = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)  # Create a player instance for demonstration
    while True:
        log_state()
        for event in pygame.event.get():
            screen.fill("black")
            if event.type == pygame.QUIT:
                pygame.quit()
                return


        # Game logic and rendering would go here     
        Player_1.draw(screen)  # Draw the player for demonstration
        Player_1.update(dt)  
        pygame.display.flip()
        time_passed = game_clock.tick(FPS)
        dt = time_passed / 1000.0  # Convert milliseconds to seconds



if __name__ == "__main__":
    main()
