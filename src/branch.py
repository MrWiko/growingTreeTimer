import pygame

class Branch:
    def __init__(self, x, y, width, height, text, color=(200, 200, 200), hover_color=(170, 170, 170)):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.font = pygame.font.SysFont("Arial", 20)
        self.show_button = True

    def draw(self, surface):
        if self.show_button:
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
    
    def hide(self):
        self.show_button = False 

    def show(self):
        self.show_button = True
    
def line(screen, x, y, length, theta): # Draws "branches"
    r = 0.67
    deltaTheta = math.pi/6

    if length <= 1:
        return 
    
    x2 = x - length*math.cos(theta)
    y2 = y - length*math.sin(theta)
    pygame.draw.line(screen, (0, 0, 0), (x, y), (x2, y2))
    line(screen, x2, y2, length*r, theta-deltaTheta)
    line(screen, x2, y2, length*r, theta+deltaTheta)