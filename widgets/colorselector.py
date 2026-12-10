from typing import Any

import pygame

from .base import UIWidget

COLOR_BUTTON_SIZE = 20
COLOR_BUTTON_PADDING = 4


class ColorSelector(UIWidget):
    def __init__(
        self,
        rect: pygame.Rect,
        colors: list[tuple[int, int, int]],
        start_color: tuple[int, int, int],
        font: pygame.Font | None = None,
        label: str | None = None,
    ) -> None:
        if isinstance(rect, tuple):
            rect = pygame.Rect(rect)
        super().__init__(rect)
        self.colors = colors
        self._value = start_color
        self.font = font
        self.label = label

        self.buttons: list[tuple[pygame.Rect, tuple[int, int, int]]] = []

        for i, color in enumerate(colors):
            x = rect.x + i * (COLOR_BUTTON_SIZE + COLOR_BUTTON_PADDING)
            y = rect.y
            self.buttons.append(
                (pygame.Rect(x, y, COLOR_BUTTON_SIZE, COLOR_BUTTON_SIZE), color)
            )

    @property
    def value(self) -> tuple[int, int, int] | Any:
        return self._value

    def handle_event(self, event: pygame.Event) -> None:
        if event.type == pygame.MOUSEBUTTONDOWN:
            for rect, color in self.buttons:
                if rect.collidepoint(event.pos):
                    self._value = color

    def draw(self, screen: pygame.Surface) -> None:
        if not self.visible:
            return

        if self.label and self.font:
            txt = self.font.render(
                text=self.label, antialias=True, color=(255, 255, 255)
            )
            screen.blit(source=txt, dest=(self.rect.x, self.rect.y - 18))

        for rect, color in self.buttons:
            pygame.draw.rect(surface=screen, color=color, rect=rect)
            if color == self._value:
                pygame.draw.rect(screen, (255, 255, 255), rect, 2)
