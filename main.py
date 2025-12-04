import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField 
from logger import log_event
from shot import Shot
def main():
    
    print(f"Starting Asteroids with pygame version:, {pygame.version.ver}")  

    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    clock = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable =  pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    dt = 0
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    asteroid_field = AsteroidField()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)

    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt  = clock.tick(60)/1000    
        for ob in updatable:
            ob.update(dt)
        for ast in asteroids:
            if player.collides_with(ast) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for sho in shots:
                if sho.collides_with(ast) == True:
                    sho.kill()
                    ast.split()
                    log_event("asteroid_shot")
        screen.fill("black")
        for ob in drawable:
            ob.draw(screen)
        pygame.display.flip()
        
        
if __name__ == "__main__":
    main()
