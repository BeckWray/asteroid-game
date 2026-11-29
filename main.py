import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, SCORE_FONT_SIZE, SCORE_POSITION, SCORE_COLOR, STATE_GAME_OVER, STATE_GAME_PLAY, STATE_MENU, GAME_OVER_FONT_SIZE, GAME_OVER_COLOR, SCREEN_CENTER
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot
from score import Score

def main():
    pygame.init()
    clock_instance = pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    asteroidfield = AsteroidField()

    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    score = Score()
    score_font = pygame.font.Font(None, SCORE_FONT_SIZE)

    game_over_font = pygame.font.Font(None, GAME_OVER_FONT_SIZE)
    game_over_render = game_over_font.render("Game Over", True, GAME_OVER_COLOR, None)
    game_over_render_position = game_over_render.get_rect(center = SCREEN_CENTER)

    restart_font = pygame.font.Font(None, 35)
    restart_render = restart_font.render("To restart, press 'r'", True, (255, 255, 255), None)
    restart_render_position = restart_render.get_rect(center = (SCREEN_WIDTH / 2, 500))

    escape_font = pygame.font.Font(None, 35)
    escape_render = escape_font.render("To close, press 'esc'", True, (255, 255, 255), None)
    escape_render_position = escape_render.get_rect(center = (SCREEN_WIDTH / 2, 580))

    game_state = STATE_GAME_PLAY

    while True:
        dt = clock_instance.tick(60) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if game_state == STATE_GAME_OVER and event.type == pygame.KEYDOWN:
                # restart game
                if event.key == pygame.K_r:
                    for asteroid in asteroids:   
                        asteroid.kill()
                    player.reset()
                    score = Score()
                    for shot in shots:
                        shot.kill()
                    game_state = STATE_GAME_PLAY
                    
                # escape to close game when in game over screen 
                if event.key == pygame.K_ESCAPE:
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
            screen.blit(game_over_render, game_over_render_position)
            game_over_score_render = score_font.render(f"Score: {score.total_score}", True, SCORE_COLOR, None)
            game_over_score_render_position = game_over_score_render.get_rect(midtop=game_over_render_position.midbottom)
            screen.blit(game_over_score_render, game_over_score_render_position)
            screen.blit(restart_render, restart_render_position)
            screen.blit(escape_render, escape_render_position)


        pygame.display.flip()


if __name__ == "__main__":
    main()
