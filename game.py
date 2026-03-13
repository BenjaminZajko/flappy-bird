import pygame
import sys
import random
import os

pygame.init()   #spusti pygame

WIDTH = 400
HEIGHT = 600
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (135, 206, 235)

screen = pygame.display.set_mode((WIDTH, HEIGHT))   #tak to ma vyzerat
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock() #aby hra bezala plynulo

bird_x = 80
bird_y = HEIGHT // 2
bird_width = 40
bird_height = 30
bird_velocity = 0
GRAVITY = 0.5
FLAP_STRENGTH = -8

PIPE_WIDTH = 70
PIPE_GAP = 150
PIPE_SPEED = 3

pipe_x = WIDTH
pipe_height = 300

score = 0
font = pygame.font.SysFont("Arial", 40)

#game over screen
def game_over(score):
    screen.fill(BLUE)
    game_over_text = font.render("GAME OVER", True, BLACK)
    score_text = font.render("Score: " + str(score), True, BLACK)
    restart_text = font.render("Press R to restart", True, BLACK)
    screen.blit(game_over_text, (WIDTH // 2 - 100, HEIGHT // 2 - 80))
    screen.blit(score_text, (WIDTH // 2 - 70, HEIGHT // 2))
    screen.blit(restart_text, (WIDTH // 2 - 140, HEIGHT // 2 + 80))
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    python = sys.executable
                    os.execl(python, python, *sys.argv)

while True:
    for event in pygame.event.get():    #event.get() = zachytava udalosti
        if event.type == pygame.QUIT:
            game_over(score)
        if event.type == pygame.KEYDOWN:    #zachytava medzernik
            if event.key == pygame.K_SPACE:
                bird_velocity = FLAP_STRENGTH

    screen.fill(BLUE)
    bird_velocity += GRAVITY
    bird_y += bird_velocity

    # Kolízia so zemou alebo stropom
    if bird_y > HEIGHT or bird_y < 0:
        game_over(score)

    # Kolízia s rúrami
    if pipe_x < bird_x + bird_width and pipe_x + PIPE_WIDTH > bird_x:
        if bird_y < pipe_height or bird_y + bird_height > pipe_height + PIPE_GAP:
            game_over(score)

    pipe_x -= PIPE_SPEED

    if pipe_x < -PIPE_WIDTH:
        pipe_x = WIDTH
        pipe_height = random.randint(100, 400)
        score += 1

    pygame.draw.rect(screen, (255, 255, 0), (bird_x, bird_y, bird_width, bird_height))  #nakresli birda
    pygame.draw.rect(screen, (0, 200, 0), (pipe_x, 0, PIPE_WIDTH, pipe_height))
    pygame.draw.rect(screen, (0, 200, 0), (pipe_x, pipe_height + PIPE_GAP, PIPE_WIDTH, HEIGHT))
    score_text = font.render(str(score), True, BLACK)   #vytvori text
    screen.blit(score_text, (WIDTH // 2, 20))   #nakresli text
    pygame.display.flip()   #zobrazi vsetko co sme nakreslili
    clock.tick(FPS)
