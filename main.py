import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, SCORE_FONT_SIZE, SCORE_POSITION, SCORE_COLOR
from logger import log_state, log_event
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from circleshape import CircleShape
from shot import Shot
from score import Score
import sys

def main():
    pygame.init()
    clock_instance = pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidfield = AsteroidField()
    score = Score()
    score_font = pygame.font.Font(None, SCORE_FONT_SIZE)


    while True:
        log_state()
        dt = clock_instance.tick(60) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    score.add_score(asteroid.radius)
                    asteroid.split()
                    shot.kill()
                    break

        updatable.update(dt)
        screen.fill("black")
        for sprite in drawable: 
            sprite.draw(screen)
        screen.blit(score_font.render(f"Score: {score.total_score}", True, SCORE_COLOR, None), SCORE_POSITION)
        pygame.display.flip()


if __name__ == "__main__":
    main()
