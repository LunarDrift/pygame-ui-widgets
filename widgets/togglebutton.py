import pygame

from .base import UIWidget

COLOR_TOGGLED_ON = (0, 180, 0)
COLOR_TOGGLED_OFF = (180, 0, 0)


class ToggleButton(UIWidget):
    """A clickable toggle button (on/off)."""

    def __init__(
        self,
        rect: pygame.Rect,
        label: str,
        value: bool = False,
        font: pygame.Font | None = None,
    ) -> None:
        if isinstance(rect, tuple):
            rect = pygame.Rect(rect)
        super().__init__(rect)
        self.label = label
        self._value = value
        self.font = font if font else pygame.font.SysFont("ubuntu", 14)

    @property
    def value(self) -> bool:
        return self._value

    @value.setter
    def value(self, val: bool) -> None:
        self._value = val

    def handle_event(self, event: pygame.Event) -> None:
        if event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos):
            self.value = not self.value

    def draw(self, screen: pygame.Surface) -> None:
        if not self.visible:
            return

        color = COLOR_TOGGLED_ON if self.value else COLOR_TOGGLED_OFF
        pygame.draw.rect(screen, color, self.rect)

        if self.font:
            txt = self.font.render(self.label, True, (255, 255, 255))
            screen.blit(txt, txt.get_rect(center=self.rect.center))
