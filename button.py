import pygame


pygame.init()


class Button(pygame.sprite.Sprite):
    """A coloured button used in the Simon Says game."""

    def __init__(self, color_on, color_off, sound, x, y):  # Add given properties as parameters
        # Call the base class initialiser
        pygame.sprite.Sprite.__init__(self)
        # Initialize properties here
        self.color_on = color_on
        self.color_off = color_off
        self.sound = sound
        # Create a square surface for the button and fill it with the off colour
        self.image = pygame.Surface((230, 230))
        self.image.fill(self.color_off)
        # Get the rect of the image for positioning
        self.rect = self.image.get_rect()
        # Assign x, y coordinates to the top left of the sprite
        self.rect.topleft = (x, y)
        # Track click state (optional extension)
        self.clicked = False

    '''
    Draws button sprite onto pygame window when called
    '''
    def draw(self, screen):
        # blit image here
        screen.blit(self.image, (self.rect.x, self.rect.y))

    '''
    Used to check if given button is clicked/selected by player
    '''
    def selected(self, mouse_pos):
        # Check if button was selected. Pass in mouse_pos.
        return self.rect.collidepoint(mouse_pos)

    '''
    Illuminates button selected and plays corresponding sound.
    Sets button color back to default color after being illuminated.
    '''
    def update(self, screen):
        # Illuminate button by filling color here
        self.image.fill(self.color_on)
        # blit the image here so it is visible to the player
        screen.blit(self.image, (self.rect.x, self.rect.y))
        # Play sound
        self.sound.play()
        pygame.display.update()
        # Set back to off colour after the sound plays
        self.image.fill(self.color_off)
        screen.blit(self.image, (self.rect.x, self.rect.y))
        pygame.time.wait(500)
        pygame.display.update()