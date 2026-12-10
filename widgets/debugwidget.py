import pygame


class DebugWidgetMixin:
    """Mixin to add debug prints and asserts to any widget."""

    def debug_init(self) -> None:
        """Call at the end of __init__."""
        # Ensure rect is a pygame.Rect
        if hasattr(self, "rect"):
            if not isinstance(self.rect, pygame.Rect):
                print(f"[DEBUG] Converting rect to pygame.Rect: {self.rect}")
                self.rect = pygame.Rect(self.rect)
            assert isinstance(self.rect, pygame.Rect), (
                f"Rect must be pygame.Rect, got {type(self.rect)}"
            )

        # Print creation info
        label = getattr(self, "label", "?")
        val = getattr(self, "value", getattr(self, "val", None))
        print(
            f"[DEBUG] Created '{label}' at {getattr(self, 'rect', None)} with value={val}"
        )

    def debug_event(self, event: pygame.Event) -> None:
        """Call inside handle_event to trace interactions."""
        # Print mouse position & event type
        if event.type in [
            pygame.MOUSEBUTTONDOWN,
            pygame.MOUSEBUTTONUP,
            pygame.MOUSEMOTION,
        ]:
            pos = getattr(event, "pos", None)
            etype = pygame.event.event_name(event.type)
            label = getattr(self, "label", "?")
            print(f"[DEBUG EVENT] {label}: Event {etype} at {pos}")

        # Optional: track value changes
        if hasattr(self, "val"):
            print(f"[DEBUG EVENT] {self.label} current value: {self.val}")
        elif hasattr(self, "value"):
            print(f"[DEBUG EVENT] {self.label} current value: {self.value}")
