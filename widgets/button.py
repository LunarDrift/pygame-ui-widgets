import pygame


class Button:
    """Semi-transparent clickable button with optional label.

    rect: pygame.Rect(left, top, width, height)
    """

    def __init__(
        self,
        rect: pygame.Rect,
        label: str = "",
        font: pygame.Font | None = None,
        label_color: tuple[int, int, int] = (220, 220, 220),
        color: tuple[int, int, int, int] = (30, 30, 30, 180),
    ) -> None:
        if isinstance(rect, tuple):
            rect = pygame.Rect(rect)
        self.rect = rect
        self.label = label
        self.font = font or pygame.font.SysFont("ubuntu", 13)
        self.label_color = label_color
        self.color = color
        self.clicked: bool = False

    def handle_event(self, event: pygame.Event) -> bool:
        """Return True if button is clicked."""
        if (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and self.rect.collidepoint(event.pos)
        ):
            self.clicked = True
        return self.clicked

    def draw(self, screen: pygame.Surface) -> None:
        # Draw semi-transparent button
        button_surf = pygame.Surface(
            (self.rect.width, self.rect.height), pygame.SRCALPHA
        )
        button_surf.fill(self.color)
        screen.blit(button_surf, self.rect.topleft)

        # Draw label if provided
        if self.label:
            txt_surf = self.font.render(self.label, True, self.label_color)
            screen.blit(txt_surf, txt_surf.get_rect(center=self.rect.center))

    def reset(self) -> None:
        self.clicked = False
