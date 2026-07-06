import pygame, math, time 
from time import gmtime, strftime

# Button class
class Button:
    def __init__(self, x, y, width, height, text, color=(200, 200, 200), hover_color=(170, 170, 170)):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.font = pygame.font.SysFont("Arial", 20)

    def draw(self, surface):
        # change color when mouse hovers over button
        mouse_pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            current_color = self.hover_color
        else:
            current_color = self.color

        pygame.draw.rect(surface, current_color, self.rect)
        pygame.draw.rect(surface, (0, 0, 0), self.rect, 2)  # border

        text_surface = self.font.render(self.text, True, (0, 0, 0))
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                return True
        return False


# Timer part
start_time = time.time()
paused = False 
paused_time = 0 

def getTimer():
    if paused:
        global paused_time
        return strftime("%H:%M:%S", gmtime(paused_time-start_time))
    
    temp_time = time.time()
    return strftime("%H:%M:%S", gmtime(temp_time-start_time))

# Graphics part
pygame.init()

WIDTH = 800
HEIGHT = 800
r = 0.67
deltaTheta = math.pi/6
screen = pygame.display.set_mode([WIDTH, HEIGHT])
font = pygame.font.SysFont("Arial", 24)

def line(screen, x, y, length, theta):
    if length <= 1:
        return 
    x2 = x - length*math.cos(theta)
    y2 = y - length*math.sin(theta)
    pygame.draw.line(screen, (0, 0, 0), (x, y), (x2, y2))
    line(screen, x2, y2, length*r, theta-deltaTheta)
    line(screen, x2, y2, length*r, theta+deltaTheta)

def draw_box(surface, text, x, y, width, height):
    # draw the box
    pygame.draw.rect(surface, (255, 255, 255), (x, y, width, height))
    # optional border
    pygame.draw.rect(surface, (0, 0, 0), (x, y, width, height), 2)
    # render text
    text_surface = font.render(text, True, (0, 0, 0))
    # center the text inside the box
    text_rect = text_surface.get_rect(center=(x + width//2, y + height//2))
    surface.blit(text_surface, text_rect)

pause_button = Button(10, 10, 100, 40, "Pause")
reset_button = Button(120, 10, 100, 40, "Reset")
resume_button = Button(10, 60, 100, 40, "Resume")

running = True 
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if pause_button.is_clicked(event):
            paused = True 
            paused_time = time.time()


        if reset_button.is_clicked(event):
            start_time = time.time()
            paused = False

        if resume_button.is_clicked(event):
            paused = False 
        
    screen.fill((255,255,255))
    line(screen, WIDTH/2, HEIGHT/1.1, 150, math.pi/2)
    draw_box(screen, getTimer(), WIDTH/2-100, 0, 200, 60)
    pause_button.draw(screen)
    reset_button.draw(screen)
    resume_button.draw(screen)

    pygame.display.flip()


pygame.quit()