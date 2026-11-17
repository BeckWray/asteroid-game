import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, SCORE_FONT_SIZE, SCORE_POSITION, SCORE_COLOR, STATE_GAME_OVER, STATE_GAME_PLAY, STATE_MENU, GAME_OVER_FONT_SIZE, GAME_OVER_POSITION, GAME_OVER_COLOR, GAME_OVER_SCORE_POSITION
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from circleshape import CircleShape
from shot import Shot
from score import Score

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
    game_over_font = pygame.font.Font(None, GAME_OVER_FONT_SIZE)
    game_state = STATE_GAME_PLAY


    while True:
        dt = clock_instance.tick(60) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        if game_state == STATE_GAME_PLAY:
            for asteroid in asteroids:
                if player.collides_with(asteroid):
                    game_state = STATE_GAME_OVER
                    break

            for asteroid in asteroids:
                for shot in shots:
                    if asteroid.collides_with(shot):
                        score.add_score(asteroid.radius)
                        asteroid.split()
                        shot.kill()
                        break

            for sprite in drawable: 
                    sprite.draw(screen)
            screen.blit(score_font.render(f"Score: {score.total_score}", True, SCORE_COLOR, None), SCORE_POSITION)
            updatable.update(dt)

        if game_state == STATE_GAME_OVER:
            screen.blit(game_over_font.render("Game Over", True, GAME_OVER_COLOR, None), GAME_OVER_POSITION)
            screen.blit(score_font.render(f"Score: {score.total_score}", True, SCORE_COLOR, None), GAME_OVER_SCORE_POSITION)


        pygame.display.flip()


if __name__ == "__main__":
    main()
