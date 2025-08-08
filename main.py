import sys
# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame

from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from shot import *

def main():
    game_clock = pygame.time.Clock()
    dt = 0
     
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))

    updatables = pygame.sprite.Group()
    drawables = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Asteroid.containers = (updatables, drawables, asteroids)
    Player.containers = (updatables, drawables)
    AsteroidField.containers = (updatables,)
    Shot.containers = (updatables, drawables, shots)

    main_player = Player(x = SCREEN_WIDTH/2, y = SCREEN_HEIGHT/2)
    asteroidfield = AsteroidField()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatables.update(dt)
        for the_asteroid in asteroids:
            if the_asteroid.check_collisions(main_player):
                print("Game over!")
                sys.exit()
            for the_shot in shots:
                if the_shot.check_collisions(the_asteroid):
                    the_asteroid.split()
                    the_shot.kill()

        screen.fill("black")
        for drawers in drawables:
            drawers.draw(screen)

        pygame.display.flip()
        dt = game_clock.tick(60)/1000

if __name__ == "__main__":
   
    main()
