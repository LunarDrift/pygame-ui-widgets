"""A small, beginner-friendly UI system built on top of Pygame.
These widgets are designed to be simple, modular, and easy to reuse across
different projects (games, simulations, demos, tools).

This system follows an _immediate-mode_ style:

- Every frame, you handle events
- Then draw what should appear on screen
"""

from .button import Button
from .colorselector import ColorSelector
from .panel import Panel
from .settingsmenu import SettingsMenu
from .slider import Slider
from .togglebutton import ToggleButton

__all__ = ["Button", "ColorSelector", "Panel", "SettingsMenu", "Slider", "ToggleButton"]
