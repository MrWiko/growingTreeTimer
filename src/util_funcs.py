import pygame, math, random 

def remap(value, new_min, new_max):
    return new_min + (value + 1) / 2 * (new_max - new_min)

def line(screen, x, y, length, theta): # Draws "branches"
    r = 0.68
    deltaTheta = math.pi/6 + math.pi*random.random()/9

    if length <= 1:
        return 
    
    x2 = x - length*math.cos(theta)
    y2 = y - length*math.sin(theta)
    pygame.draw.line(screen, (0, 0, 0), (x, y), (x2, y2))
    
    if random.randint(0, 10) > 1:
        line(screen, x2, y2, length*r, theta-deltaTheta)
    if random.randint(0, 10) > 0:
        line(screen, x2, y2, length*r, theta+deltaTheta)

def draw_box(surface, text, x, y, width, height): # Box for the timer 
    font = pygame.font.SysFont("Arial", 24)
    # draw the box
    pygame.draw.rect(surface, (255, 255, 255), (x, y, width, height))
    # optional border
    pygame.draw.rect(surface, (0, 0, 0), (x, y, width, height), 2)
    # render text
    text_surface = font.render(text, True, (0, 0, 0))
    # center the text inside the box
    text_rect = text_surface.get_rect(center=(x + width//2, y + height//2))
    surface.blit(text_surface, text_rect)