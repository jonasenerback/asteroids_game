import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0
    frame_rate = 60

    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)


    while(True):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print("Lets exit")
                return
            screen.fill((0,0,0))
            player.update(dt)
            player.draw(screen)
            pygame.display.flip()
        dt = game_clock.tick(frame_rate)/1000


if __name__ == "__main__":
    main()
