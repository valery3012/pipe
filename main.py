from pygame import *
import sounddevice as sd
import numpy as np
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
player_img = transform.scale(image.load("player.png"), (100,100))

player = Bird(100,200,100,100,(0,255,0), image = player_img)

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

fs = 16000
block = 256
mic_level = 0.0

def audio_cb(indata,frames,time,status):
    global mic_level
    if status:
        return
    
    rms = float(np.sqrt(np.mean(indata**2)))
    mic_level = 0.85 * mic_level + 0.15 * rms

y_vel = 0.0
gravity = 0.6
THRASH = 0.02
IMPULSE = -3.0

with sd.InputStream(samplerate = fs, channels = 1, blocksize = block, callback = audio_cb):
    while running:
        for e in event.get():
            if e.type == QUIT:
                running = False

        screen.fill(('sky blue'))
        
        player.draw(screen)
        #player.move()
        
        if mic_level > THRASH:
            y_vel += IMPULSE
        y_vel += gravity
        player.rect.y += int(y_vel)

        if player.rect.y < 0:
            player.rect.top = 0
            if y_vel < 0:
                y_vel = 0.0

        if player.rect.bottom > window_size[1]:
            player.rect.bottom = window_size[1]
            y_vel = 0.0
        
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

        if lose and wait > 1:
            for pipe in pipes:
                pipe.rect.x += 8
            wait -= 1
        else: 
            lose = False
            wait = 40

        display.update()
        clk.tick(FPS)