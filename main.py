import pygame 
from constants import * 
from logger import log_state 
from logger import log_event
from player import *
from circleshape import *
from asteroid import *
from asteroidfield import *
from shot import *
import sys

def main():
    # Text to be displayed at launch
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f'Screen width: {SCREEN_WIDTH}')
    print(f'Screen height: {SCREEN_HEIGHT}')
    # start pygame
    pygame.init()
    # display settings 
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    # initializing game clock
    Clock = pygame.time.Clock()
    dt = 0
    score = 0
    
    #creating groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()


    # adding the player class to appropriate group containers. 
    Player.containers = (updatable, drawable)

    # adding the asteroid class to appropriate group containers
    Asteroid.containers = (asteroids,updatable, drawable) 
    AsteroidField.containers = (updatable)

    Shot.containers = (drawable, updatable, shots)


    # initializing player
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2) 
    asteroidfield = AsteroidField()    

    # Game loop 
    while True: 
        # logging 
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT: 
                return
        #update game clock
        dt = Clock.tick(60)/1000
        screen.fill("black")
        updatable.update(dt)
        
        #collisions
        for rock in asteroids: 
            if rock.collides_with(player):
                log_event("player_hit")
                print(f"Game over! You shot {score} asteroids!") 
                sys.exit()
            for bullet in shots: 
                if rock.collides_with(bullet): 
                    log_event("asteroid_shot")
                    rock.split()
                    bullet.kill()
                    score += 1
        

        for drawing in drawable: 
            drawing.draw(screen) 
        pygame.display.flip()

# Run the main loop 
if __name__ == "__main__":
    main()
