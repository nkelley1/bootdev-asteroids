import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    # print(
    #     f"Starting Asteroids with pygame version: {pygame.version.ver}\nScreen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}"
    # )

    # initialize pygame
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # FPS handler
    game_clock = pygame.time.Clock()
    dt = 0

    # Initialize groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Asteroid Sprite Handler
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()

    # Player Sprite Handler
    Player.containers = (updatable, drawable)
    player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)

    # Shot Sprite Handler
    Shot.containers = (shots, updatable, drawable)

    # game loop
    while True:
        # log handling
        log_state()

        # exit handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            pass

        # tick handling
        tick_time = game_clock.tick(60)
        dt = tick_time / 1000

        # screen handling
        screen.fill("black")

        # updatable handling
        for object in updatable:
            object.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        # drawable handling
        for object in drawable:
            object.draw(screen)

        # screen handling
        pygame.display.flip()


if __name__ == "__main__":
    main()
