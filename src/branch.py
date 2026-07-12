import math
import pygame

# level 0 draws its id from the full range; each level deeper uses a band
# that's SHRINK_FACTOR times as wide as the level before it, centered on the
# same midpoint - siblings within a level stay spread out, but whole levels
# drift closer together the deeper the tree grows
ID_BASE_RANGE = (0, 100)
ID_SHRINK_FACTOR = 0.8

def id_range_for_level(level):
    base_low, base_high = ID_BASE_RANGE
    center = (base_low + base_high) / 2
    half_width = (base_high - base_low) / 2 * (ID_SHRINK_FACTOR ** level)
    return center - half_width, center + half_width

class Branch:
    def __init__(self, x, y, length, angle, width, level, id):
        self.x = x
        self.y = y
        self.length = length
        self.angle = angle
        self.width = width
        self.level = level
        self.branch_id = id
        self.is_end = True if length < 1 else False

        # precompute the branch's tip, so children can start from here
        rad = math.radians(self.angle)
        self.end_x = self.x + self.length * math.sin(rad)
        self.end_y = self.y - self.length * math.cos(rad)

    def draw(self, surface):
        # a small blank surface, exactly branch-sized, to draw the shape onto
        # before rotating it (rotating the final pixels is easier than
        # rotating rect-drawing math)
        temp_surface = pygame.Surface((self.width, self.length), pygame.SRCALPHA)

        # the un-rotated branch: a rounded bar filling that surface,
        # pointing straight up (tip at the top, base at the bottom)
        color = (167, 123, 12) if self.is_end else  (0, 0, 0)
        pygame.draw.rect(temp_surface, color, (0, 0, self.width, self.length), border_radius=2)

        # rotate to the branch's actual angle; negated because pygame rotates
        # counterclockwise for positive angles, but self.angle increases clockwise
        rotated = pygame.transform.rotate(temp_surface, -self.angle)

        # anchor the rotated image at the branch's midpoint (not self.x, self.y,
        # which is only the base) so it spans from base to tip correctly
        mid_x = (self.x + self.end_x) / 2
        mid_y = (self.y + self.end_y) / 2
        rotated_rect = rotated.get_rect(center=(mid_x, mid_y))

        surface.blit(rotated, rotated_rect)



    
