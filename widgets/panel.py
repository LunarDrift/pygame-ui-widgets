import pygame

from .base import UIWidget
from .button import Button

"""
Generic UI panel container.
Not currently used, but kept for future UI layouts.
"""


class Panel:
    """Container for sliders, buttons, or other UI elements."""

    def __init__(
        self,
        rect: pygame.Rect,
        bg_color: tuple[int, int, int] = (50, 50, 50),
        border_color: tuple[int, int, int] = (255, 255, 255),
        border_width: int = 2,
    ) -> None:
        self.rect = pygame.Rect(rect)
        self.bg_color = bg_color
        self.border_color = border_color
        self.border_width = border_width
        self.elements: list[UIWidget | Button] = []  # sliders, buttons, etc.

    def add_element(self, element: UIWidget | Button) -> None:
        self.elements.append(element)

    def handle_event(self, event: pygame.Event) -> None:
        for e in self.elements:
            if hasattr(e, "handle_event"):
                e.handle_event(event)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.rect(surface=screen, color=self.bg_color, rect=self.rect)
        pygame.draw.rect(
            surface=screen,
            color=self.border_color,
            rect=self.rect,
            width=self.border_width,
        )
        for e in self.elements:
            if hasattr(e, "draw"):
                e.draw(screen)
