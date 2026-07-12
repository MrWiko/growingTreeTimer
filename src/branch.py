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
        self.done = False 
        self.is_end = True if length < 1 else False

        # precompute the branch's tip, so children can start from here
        rad = math.radians(self.angle)
        self.end_x = self.x + self.length * math.sin(rad)
        self.end_y = self.y - self.length * math.cos(rad)

    def draw(self, surface, time_percentage):
        # a small blank surface, exactly branch-sized, to draw the shape onto
        # before rotating it (rotating the final pixels is easier than
        # rotating rect-drawing math)
        length_in_prog = self.length

        if time_percentage >= 0.98:
            self.done = True
        if not self.done:
            length_in_prog *= time_percentage

        # never let this hit 0 - pygame.Surface rejects non-positive sizes
        length_in_prog = max(1, int(length_in_prog))

        temp_surface = pygame.Surface((self.width, length_in_prog), pygame.SRCALPHA)

        # the un-rotated branch: a rounded bar filling that surface,
        # pointing straight up (tip at the top, base at the bottom)
        color = (167, 123, 12) if self.is_end else  (0, 0, 0)
        pygame.draw.rect(temp_surface, color, (0, 0, self.width, length_in_prog), border_radius=2)

        # rotate to the branch's actual angle; negated because pygame rotates
        # counterclockwise for positive angles, but self.angle increases clockwise
        rotated = pygame.transform.rotate(temp_surface, -self.angle)

        # anchor using the CURRENT (possibly partial) tip, not the final
        # self.end_x/self.end_y - those are the full-grown tip, so anchoring
        # on them would keep the shape centered on the full branch's midpoint
        # and make it grow outward from the middle instead of from the base
        rad = math.radians(self.angle)
        current_end_x = self.x + length_in_prog * math.sin(rad)
        current_end_y = self.y - length_in_prog * math.cos(rad)

        mid_x = (self.x + current_end_x) / 2
        mid_y = (self.y + current_end_y) / 2
        rotated_rect = rotated.get_rect(center=(mid_x, mid_y))

        surface.blit(rotated, rotated_rect)



    
