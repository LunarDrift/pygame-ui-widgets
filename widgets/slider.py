import pygame

from .base import UIWidget


class Slider(UIWidget):
    """A slider with optional label and value display for settings menus."""

    def __init__(
        self,
        rect: pygame.Rect,
        min_val: float,
        max_val: float,
        start_val: float | None = None,
    ) -> None:
        if isinstance(rect, tuple):
            rect = pygame.Rect(rect)
        super().__init__(rect)
        self.min_val = min_val
        self.max_val = max_val
        self._value = start_val if start_val is not None else (min_val + max_val) / 2
        self.grabbed = False

        self.handle_rect = pygame.Rect(rect.x, rect.y, 10, rect.height)
        self._sync_handle()

    def _sync_handle(self) -> None:
        percent = (self._value - self.min_val) / (self.max_val - self.min_val)
        self.handle_rect.centerx = self.rect.left + percent * self.rect.width

    @property
    def value(self) -> float:
        return self._value

    @value.setter
    def value(self, val) -> None:
        self._value = max(self.min_val, min(self.max_val, val))
        self._sync_handle()

    def handle_event(self, event: pygame.Event) -> None:
        if event.type == pygame.MOUSEBUTTONDOWN and self.handle_rect.collidepoint(
            event.pos
        ):
            self.grabbed = True
        elif event.type == pygame.MOUSEBUTTONUP:
            self.grabbed = False
        elif event.type == pygame.MOUSEMOTION and self.grabbed:
            rel_x = max(0, min(event.pos[0] - self.rect.x, self.rect.width))
            ratio = rel_x / self.rect.width
            self.value = self.min_val + ratio * (self.max_val - self.min_val)

    def draw(self, screen: pygame.Surface) -> None:
        if not self.visible:
            return

        pygame.draw.rect(surface=screen, color=(100, 100, 100), rect=self.rect)
        pygame.draw.rect(surface=screen, color=(200, 200, 200), rect=self.handle_rect)
