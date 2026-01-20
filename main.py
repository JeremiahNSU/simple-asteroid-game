import sys
import pygame 
from constants import *  
from logger import log_state, log_event
# from circleshape import CircleShape
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
def main():
    pygame.init()
    game_clock = pygame.time.Clock()
    dt = 0
    FPS = 60
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    version = pygame.version.ver
    
    updatable = pygame.sprite.Group() # Group for updatable sprites
    drawable = pygame.sprite.Group() # Group for drawable sprites
    
    Player.containers = (updatable, drawable)
    Player_1 = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)  # Create a player instance
    
    
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()

    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    while True:
        log_state()
        for event in pygame.event.get():
            screen.fill("black")
            if event.type == pygame.QUIT:
                pygame.quit()
                return


        # Game logic and rendering   
        for sprite in drawable:
            sprite.draw(screen)
        updatable.update(dt)
        for asteroid in asteroids:
            if Player_1.collides_with(asteroid):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
        #refresh display
        pygame.display.flip()
        #control frame rate
        time_passed = game_clock.tick(FPS)
        dt = time_passed / 1000.0  # Convert milliseconds to seconds



if __name__ == "__main__":
    main()
