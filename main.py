import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, SCORE_FONT_SIZE, SCORE_POSITION, SCORE_COLOR, STATE_GAME_OVER, STATE_GAME_PLAY, STATE_MENU, GAME_OVER_FONT_SIZE, GAME_OVER_COLOR, SCREEN_CENTER, PROMPT_FONT_SIZE, PROMPT_GAP_SIZE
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
    game_over_render_position = game_over_render.get_rect(center = (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 3))
    game_over_base = game_over_render_position.midbottom
    game_over_prompt_gap = (game_over_base[0], game_over_base[1] + PROMPT_GAP_SIZE)

    title_font = pygame.font.Font(None, GAME_OVER_FONT_SIZE)
    title_render = title_font.render("ASTEROIDS", True, (255, 255, 255), None)
    title_render_position = title_render.get_rect(center = SCREEN_CENTER)

    start_game_font = pygame.font.Font(None, PROMPT_FONT_SIZE)
    start_game_render = start_game_font.render("Press 'enter' to start", True, (255, 255, 255), None)
    start_game_render_position = start_game_render.get_rect(midtop = title_render_position.midbottom)

    quit_game_font = pygame.font.Font(None, PROMPT_FONT_SIZE)
    quit_game_render = quit_game_font.render("Press 'esc' to quit", True, (255, 255, 255), None)
    quit_game_render_position = quit_game_render.get_rect(midtop = start_game_render_position.midbottom)

    game_state = STATE_MENU

    while True:
        dt = clock_instance.tick(60) / 1000
        for event in pygame.event.get():
            if game_state == STATE_MENU and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    game_state = STATE_GAME_PLAY
                if event.key == pygame.K_ESCAPE:
                    return
            if event.type == pygame.QUIT:
                return
            if game_state == STATE_GAME_OVER and event.type == pygame.KEYDOWN:
                # restart game from game over menu
                if event.key == pygame.K_r:
                    for asteroid in asteroids:   
                        asteroid.kill()
                    player.reset()
                    score = Score()
                    for shot in shots:
                        shot.kill()
                    game_state = STATE_GAME_PLAY
                    
                # escape to close game when in game over menu 
                if event.key == pygame.K_ESCAPE:
                    return

        screen.fill("black")

        # Main Menu screen
        if game_state == STATE_MENU:
            screen.blit(title_render, title_render_position)
            screen.blit(start_game_render, start_game_render_position)
            screen.blit(quit_game_render, quit_game_render_position)
               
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
            game_over_score_render_position = game_over_score_render.get_rect(midtop = game_over_render_position.midbottom)
            screen.blit(game_over_score_render, game_over_score_render_position)

            restart_font = pygame.font.Font(None, PROMPT_FONT_SIZE)
            restart_render = restart_font.render("Press 'r' to restart", True, (255, 255, 255), None)
            restart_render_position = restart_render.get_rect(midtop = game_over_prompt_gap)
            screen.blit(restart_render, restart_render_position)

            escape_font = pygame.font.Font(None, PROMPT_FONT_SIZE)
            escape_render = escape_font.render("Press 'esc' to quit", True, (255, 255, 255), None)
            escape_render_position = escape_render.get_rect(midtop = restart_render_position.midbottom)
            screen.blit(escape_render, escape_render_position)


        pygame.display.flip()


if __name__ == "__main__":
    main()
