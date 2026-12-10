import random

import pygame

from widgets.button import Button
from widgets.colorselector import ColorSelector
from widgets.settingsmenu import SettingsMenu
from widgets.slider import Slider
from widgets.togglebutton import ToggleButton

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 640, 480
FPS = 60


class ParticleDemo:
    def __init__(self) -> None:
        # Pygame initialization stuff
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        font = pygame.font.SysFont("ubuntu", 14)

        self.settings_button = Button(
            rect=(10, 10, 100, 30), label="Settings", font=font, color=(0, 100, 200)
        )

        self.menu = SettingsMenu(rect=(120, 10, 220, 200), font=font)
        self.menu.add_widget(
            name="speed",
            widget=Slider(
                rect=(140, 50, 160, 14),
                min_val=1,
                max_val=20,
                start_val=5,
            ),
        )
        self.menu.add_widget(
            name="toggle",
            widget=ToggleButton(
                rect=(140, 80, 160, 22),
                label="Toggle Button",
                value=True,
                font=font,
            ),
        )
        self.menu.add_widget(
            name="color",
            widget=ColorSelector(
                rect=(140, 120, 160, 20),
                colors=[(255, 0, 0), (0, 255, 0), (0, 0, 255)],
                start_color=(255, 0, 0),
                font=font,
                label="Color",
            ),
        )

        self.particles = [
            (random.randint(0, WIDTH), random.randint(0, HEIGHT)) for _ in range(50)
        ]

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            self.settings_button.handle_event(event)
            if self.settings_button.clicked:
                self.menu.open = not self.menu.open
                self.settings_button.reset()

            self.menu.handle_event(event)

    def update(self):
        speed = int(self.menu.get("speed"))
        toggle = self.menu.get("toggle")
        color = self.menu.get("color")

        new_particles = []
        for x, y in self.particles:
            x += random.randint(-speed, speed)
            y += random.randint(-speed, speed)
            x = max(0, min(WIDTH, x))
            y = max(0, min(HEIGHT, y))
            new_particles.append((x, y))
        self.particles = new_particles

        if not toggle:
            self.screen.fill((30, 30, 30))

        for x, y in self.particles:
            pygame.draw.circle(self.screen, color, (x, y), 5)

    def draw(self):
        self.screen.fill((30, 30, 30))
        for x, y in self.particles:
            pygame.draw.circle(self.screen, self.menu.get("color"), (x, y), 5)

        self.settings_button.draw(self.screen)
        self.menu.draw(self.screen)
        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()


if __name__ == "__main__":
    ParticleDemo().run()
