import pygame

from .base import UIWidget

PANEL_COLOR: tuple[int, int, int] = (30, 30, 30, 220)
PANEL_BORDER: tuple[int, int, int] = (180, 180, 180)
TEXT_COLOR: tuple[int, int, int] = (240, 240, 240)


class SettingsMenu:
    def __init__(self, rect: pygame.Rect, font: pygame.Font) -> None:
        if isinstance(rect, tuple):
            rect = pygame.Rect(rect)
        self.rect = rect
        self.font = font
        self.open: bool = True

        self.widgets: dict[str, UIWidget] = {}  # name -> widget
        self._order: list[UIWidget] = []  # draw order

    # ----------------------------
    # Public API
    # ----------------------------
    def add_widget(self, name: str, widget: UIWidget) -> None:
        """Register a widget under a name."""
        self.widgets[name] = widget
        self._order.append(widget)

    def get(self, name: str):
        """Read a widget's value."""
        return self.widgets.get(name).value
        return self.widgets[name].value

    def set(self, name: str, value: UIWidget) -> None:
        """Set a widget's value."""
        self.widgets[name].value = value

    # ----------------------------
    # Event Handling
    # ----------------------------
    def handle_event(self, event: pygame.Event) -> None:
        if not self.open:
            return

        for widget in self.widgets.values():
            widget.handle_event(event)

    # ----------------------------
    # Drawing
    # ----------------------------
    def draw(self, screen: pygame.Surface) -> None:
        if not self.open:
            return

        self._draw_panel(screen)

        for widget in self._order:
            widget.draw(screen)

    # ----------------------------
    # Internal Helpers
    # ----------------------------
    def _draw_panel(self, screen: pygame.Surface) -> None:
        panel = pygame.Surface(self.rect.size, pygame.SRCALPHA)
        panel.fill(PANEL_COLOR)
        screen.blit(panel, self.rect.topleft)

        pygame.draw.rect(screen, PANEL_BORDER, self.rect, 2, border_radius=8)
