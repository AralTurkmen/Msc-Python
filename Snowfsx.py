import pygame
from screeninfo import get_monitors
from Flake import Flake

# Window Setup
####################################################################
for m in get_monitors():
    height = m.height
    width = m.width
pygame.init()
flags = pygame.OPENGL | pygame.FULLSCREEN
screen = pygame.display.set_mode((width, height), flags, vsync=1)
clock = pygame.time.Clock()
####################################################################

def fsxlogic():
    return None

def main():
    while True:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("black")

        # RENDER YOUR GAME HERE
        fsxlogic()

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()

main()


