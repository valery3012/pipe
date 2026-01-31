from pygame import *
from BirdClass import Bird
from PipeClass import Pipe
from random import randint
init()

window_size = 1200,600
FPS = 60
running = True
lose = False

main_font = font.SysFont("Arial",100)
score = 0

screen = display.set_mode(window_size)
display.set_caption("Flappy bird")
clk = time.Clock()

player = Bird(100,200,100,100,(0,255,0))

PIPE_BASE = image.load("pipe.png")
PIPE_W, PIPE_H = 120, 480
PIPE_BOTTOM = transform.scale(PIPE_BASE, (PIPE_W, PIPE_H))
PIPE_TOP = transform.flip(PIPE_BOTTOM, False, True)

def generate_pipes(count, width = 140, gap = 280, min_height = 50,
                   max_height = 480, distance = 650):
    
    pipes = []
    start_x = window_size[0]
    for i in range(count):
        height = randint(min_height,max_height)
        top_pipe = Pipe(start_x,height-PIPE_H,width,480,(255,255,0), image = PIPE_TOP)
        bottom_pipe = Pipe(start_x, height+gap,width, 480, (255,255,0), image = PIPE_BOTTOM)
        pipes.extend([top_pipe,bottom_pipe])
        start_x += distance
    return pipes

pipes = generate_pipes(150)
while running:
    for e in event.get():
        if e.type == QUIT:
            running = False

    screen.fill(('sky blue'))
    
    player.draw(screen)
    player.move()
    
    for pipe in pipes[:]:
        if not lose:
            pipe.move()
        pipe.draw(screen)

        if pipe.rect.x <= -100:
            pipes.remove(pipe)
            score += 0.5
    
        if player.rect.colliderect(pipe.rect):
            lose = True
    
    if len(pipes) < 0:
        pipes = pipes + generate_pipes(150)

    if player.rect.y >= window_size[1] - player.rect.height : lose = True

    score_text = main_font.render(f"{int(score)}", 1, 'black')
    centee_pos = window_size[0]//2 - score_text.get_rect().w
    screen.blit(score_text,(centee_pos, 40))

    display.update()
    clk.tick(FPS)