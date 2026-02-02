import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, SHOT_RADIUS
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    print("Starting Asteroids with pygame version: VERSION")
    print(
	"Screen width: 1280"
	"Screen height: 720")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    
    #Player information below this line
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2) 
    
    #asteroid information below this line
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()
   
   #shots information below this line
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)

   #Game loop starts
    while True:
            log_state()
            for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                                return          
            screen.fill("black")
            for obj in updatable:
                obj.update(dt)
    
            for obj in drawable:
                obj.draw(screen)
            
            for asteroid in asteroids:
                if asteroid.collides_with(player):
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()
            
            for asteroid in asteroids:
                for shot in shots:
                      if asteroid.collides_with(shot):
                            log_event("asteroid_shot")
                            asteroid.split()
                            shot.kill()
                
            pygame.display.flip()
            dt = clock.tick(60) / 1000
            


if __name__ == "__main__":
    main()
