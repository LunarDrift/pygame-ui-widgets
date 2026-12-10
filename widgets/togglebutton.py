import pygame

from .base import UIWidget


class ToggleButton(UIWidget):
    """A clickable toggle button (on/off)."""

    def __init__(self, rect, label, value=False, font=None):
        if isinstance(rect, tuple):
            rect = pygame.Rect(rect)
        super().__init__(rect)
        self.label = label
        self._value = value
        self.font = font

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, val):
        self._value = bool(val)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos):
            self.value = not self.value

    def draw(self, screen):
        if not self.visible:
            return

        color = (0, 180, 0) if self.value else (180, 0, 0)
        pygame.draw.rect(screen, color, self.rect)

        if self.font:
            txt = self.font.render(self.label, True, (255, 255, 255))
            screen.blit(txt, txt.get_rect(center=self.rect.center))
