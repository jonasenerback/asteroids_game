import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0
    frame_rate = 60
    
    updatable_group = pygame.sprite.Group()
    drawable_group = pygame.sprite.Group()
    asteorid_group = pygame.sprite.Group()
    shot_group = pygame.sprite.Group()

    Player.containers = (updatable_group, drawable_group)
    Asteroid.containers = (asteorid_group, updatable_group, drawable_group)
    AsteroidField.containers = (updatable_group)
    Shot.containers = (shot_group, updatable_group, drawable_group)


    
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()

    while(True):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print("Lets exit")
                return
        
        screen.fill((0,0,0)) # Should this be moved outside of the main game loop?
        
        # Update all objects
        updatable_group.update(dt)
        
        # Draw all objects
        for item in drawable_group:
            item.draw(screen)

        #Check for collision between player and astroids
        for asteorid in asteorid_group:
            collision_result = asteorid.collision(player)
            if collision_result:
                print("Collision detected")
                print("---- Game Over ----")
                sys.exit(0)

        # Check for collisions between shots and asteorids
        for asteroid in asteorid_group:
            for shot in shot_group:
                if asteroid.collision(shot):
                    asteroid.split()

        # Update screen
        pygame.display.flip()
        dt = game_clock.tick(frame_rate)/1000


if __name__ == "__main__":
    main()
