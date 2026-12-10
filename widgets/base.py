import pygame


class UIWidget:
    """Base class for all UI widgets."""

    def __init__(self, rect: pygame.Rect) -> None:
        if isinstance(rect, tuple):
            rect = pygame.Rect(rect)
        self.rect = rect
        self.visible: bool = True

    def handle_event(self, event: pygame.Event) -> None:
        # Child classes must override
        pass

    def draw(self, screen: pygame.Surface) -> None:
        # Child classes must override
        pass

    @property
    def value(self) -> None:
        return None
