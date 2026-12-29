import pygame
import sys
pygame.init()

default = {
    "width": 856,
    "height": 640,
    "title": "GitHub GitHub Git Git GIT",
    "bgcolor": [255, 255, 255],
    "flags": pygame.RESIZABLE
}

class Window:
    def __init__(self):
        self.active = False

        self.width = 0
        self.height = 0

        self.title = ""
        self.bgcolor = [0, 0, 0]

        self.windfl = 0

        self.sfc = None

        self.clock = None

    def setup_window(self, default):
        self.active = True
        
        self.width = default["width"]
        self.height = default["height"]
        
        self.title = default["title"]
        self.bgcolor = default["bgcolor"]
        
        self.windfl = default["flags"]

        # Building Display/Surface

        self.sfc = pygame.display.set_mode((self.width, self.height), self.windfl)
        pygame.display.set_caption(self.title)

        self.clock = pygame.time.Clock()

    def end(self):
        self.active = False

    def newFrame(self):
        self.sfc.fill(self.bgcolor)

        pygame.display.flip()

    def sys_main(self):
        if not self.active:
            return self.active
                
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.end()

        self.newFrame()

        self.clock.tick(60)

        return self.active


# setup
window = Window()

window.setup_window(default)

while window.sys_main():
    continue

pygame.quit()
sys.exit()
