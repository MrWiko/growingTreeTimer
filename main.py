import pygame, math, time, random
from time import gmtime, strftime
from src import Button, line, draw_box, Branch
# or from src.draw_funcs import *

# Timer part
start_time = time.time()
paused = False 
paused_time = 0 
elapsed_time = 0 # Total time of the session 
pauses_total = 0 # Total time of all pauses 
pauses_temp = 0 

def getTimer():
    temp_time = time.time()
    global elapsed_time, pauses_total, start_time, pauses_temp

    elapsed_time = temp_time - start_time - pauses_total

    if paused:
        global paused_time
        pauses_temp = temp_time - paused_time
        return strftime("%H:%M:%S", gmtime(paused_time-start_time-pauses_total))
    
    return strftime("%H:%M:%S", gmtime(elapsed_time))

# Graphics part
pygame.init()

WIDTH = 800
HEIGHT = 800
screen = pygame.display.set_mode([WIDTH, HEIGHT])
font = pygame.font.SysFont("Arial", 24)


pause_button = Button(10, 10, 100, 40, "Pause")
start_button = Button(WIDTH/2-50, 70, 100, 40, "Start")
reset_button = Button(120, 10, 100, 40, "Reset")
resume_button = Button(10, 60, 100, 40, "Resume")

# Pygame loop 

started = False 
running = True 
screen.fill((255,255,255))
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if pause_button.is_clicked(event):
            paused = True 
            pauses_temp = 0
            paused_time = time.time()
            pause_button.hide()
            resume_button.show()

        if reset_button.is_clicked(event):
            start_time = time.time()
            paused = False
            paused_time = 0 
            elapsed_time = 0 
            pauses_total = 0 
            pauses_temp = 0 

        if resume_button.is_clicked(event):
            paused = False 
            pauses_total += pauses_temp
            resume_button.hide()
            pause_button.show()

        if start_button.is_clicked(event):
            started = True 
            resume_button.hide()
            screen.fill((255,255,255))
            line(screen, WIDTH/2, HEIGHT/1.1, 130, math.pi/2) # Actual tree drawing

        if event.type == pygame.KEYDOWN and event.key == pygame.K_w:        
            screen.fill((255,255,255))
            line(screen, WIDTH/2, HEIGHT/1.1, 130, math.pi/2) # Actual tree drawing

    if started: 
        draw_box(screen, getTimer(), WIDTH/2-100, 0, 200, 60)
        pause_button.draw(screen)
        reset_button.draw(screen)
        resume_button.draw(screen)

    if not started:
        start_button.draw(screen)

    pygame.display.flip()


pygame.quit()