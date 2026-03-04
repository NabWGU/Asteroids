import pygame
import sys
from constants import *
from logger import log_state, log_event
from circleshape import CircleShape
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print("Starting Asteroids with pygame version: 2.6.1")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
   
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)

    AsteroidField.containers = (updatable)
    AsteroidField()
    
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        updatable.update(dt)
        for playerFrame in drawable:
            playerFrame.draw(screen)
        
        for _asteroid in asteroids:
            if _asteroid.collides_with(player):
                log_event("player_hit")
                print("Game_over!")
                sys.exit()
                
        for _asteroid in asteroids:
            for shot in shots:
                if _asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    _asteroid.kill()
                    shot.kill()
 
        pygame.display.flip()
        dt = clock.tick(60) / 1000 # clock.tick > miliseconds

        #print(f"{dt}")


if __name__ == "__main__":
    main()
