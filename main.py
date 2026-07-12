import pygame, math, time, random
from time import gmtime, strftime
from src import Button, line, draw_box, Branch, remap, id_range_for_level
from opensimplex import noise2
# or from src.draw_funcs import *

# Timer part
start_time = time.time()
paused = False 
paused_time = 0 
elapsed_time = 0 # Total time of the session 
pauses_total = 0 # Total time of all pauses 
pauses_temp = 0 

growth_rate = 0.02 # each new branch appears every x SECONDS

def getTimer():
    temp_time = time.time()
    global elapsed_time, pauses_total, start_time, pauses_temp

    elapsed_time = temp_time - start_time - pauses_total

    if paused:
        global paused_time
        pauses_temp = temp_time - paused_time
        elapsed_time = paused_time-start_time-pauses_total
    
    return strftime("%H:%M:%S", gmtime(elapsed_time))

# Graphics part
pygame.init()

WIDTH = 800
HEIGHT = 800
screen = pygame.display.set_mode([WIDTH, HEIGHT])
font = pygame.font.SysFont("Arial", 24)

flower_image = pygame.transform.scale(pygame.image.load('imgs\\flower_new.webp'), (30, 30))

root_id = random.uniform(*id_range_for_level(0))
root = Branch(WIDTH/2, HEIGHT/1.1, 100, random.randint(-10, 10), 6, 0, root_id)
branches_todo: list[Branch] = []
temp_todo: list[Branch] = []
branches_done: list[Branch] = []
branches_todo.append(root) 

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
            branches_done.clear()
            branches_todo.clear()
            branches_todo.append(root)

        if resume_button.is_clicked(event):
            paused = False 
            pauses_total += pauses_temp
            resume_button.hide()
            pause_button.show()

        if start_button.is_clicked(event):
            start_time = time.time()
            started = True 
            resume_button.hide()
            screen.fill((255,255,255))

    screen.fill((255,255,255))

    if started: 
        draw_box(screen, getTimer(), WIDTH/2-100, 0, 200, 60)
        pause_button.draw(screen)
        reset_button.draw(screen)
        resume_button.draw(screen)

        for i in range(len(branches_todo)):
            branches_done.append(branches_todo[i])

            new_length = branches_todo[i].length - 10
            if branches_todo[i].level > 15 or new_length <= 1:
                branches_todo[i].is_end = True
                continue

            child_level = branches_todo[i].level + 1

            children = random.randint(1, 3)
            level_low, level_high = id_range_for_level(child_level)
            slice_width = (level_high - level_low) / children
            for c in range(children):
                slice_low = level_low + c * slice_width
                child_id = random.uniform(slice_low, slice_low + slice_width)
                noise_value = noise2(child_id, branches_todo[i].level)
                length_value = branches_todo[i].length
                angle_value = random.randint(-80, 80)
                width_value = remap(noise_value, 2, 6)

                temp_todo.append(Branch(branches_todo[i].end_x, branches_todo[i].end_y,
                                        length_value - 10,
                                        angle_value, width_value, child_level, child_id))
        
        branches_todo = temp_todo.copy()
        temp_todo.clear()

        for branch in branches_done[:int(elapsed_time//growth_rate+1)]:
            branch.draw(screen, elapsed_time/growth_rate-elapsed_time//growth_rate)
            if branch.is_end:
                screen.blit(flower_image, (branch.end_x, branch.end_y))


    if not started:
        start_button.draw(screen)

    pygame.display.flip()


pygame.quit()