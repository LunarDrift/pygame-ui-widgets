# Pygame UI Widgets

A small, beginner-friendly UI system built on top of Pygame.
These widgets are designed to be simple, modular, and easy to reuse across
different projects (games, simulations, demos, tools).

This system follows an _immediate-mode_ style:

- Every frame, you handle events
- Then draw what should appear on screen

Basic demo script available in the `demos/` directory. To run it:

```sh
# Make sure you're in the root directory
git clone https://github.com/LunarDrift/pygame-ui-widgets
cd pygame-ui-widgets

# Use uv to create a virtual environment
# and manage packages
uv sync
source .venv/bin/activate

# Run the demo
python3 -m demos.particle_demo

# Exit out of the virtual environment
deactivate
```

---

## Overview of Components

- **UIWidget** – Base class for most widgets
- **Button** – Standalone clickable button (does **not** inherit from `UIWidget`)
- **Slider** – Numeric value selector
- **ToggleButton** – On/off switch
- **ColorSelector** – Choose a color from presets
- **SettingsMenu** – Container panel that manages widgets

---

## UIWidget (Base Class)

```python
class UIWidget:
  def __init__(self, rect: pygame.Rect):
        self.rect = pygame.Rect(rect)
        self.visible = True
```

**Purpose**:

The base class that all settings widgets inherit from.

It provides:

- A `rect` (position & size)
- A `visible` flag
- A shared interface (`handle_event`, `draw`, `value`)

### Why it exists

- Gives all widgets the _same shape_ from the menu's point of view
- Allows `SettingsMenu` to treat all widgets uniformly

### What child classes must do

Each widget must implement:

- `handle_event(event)`
- `draw(screen)`
- `value` property

---

## Button (Standalone)

```python
Button(
  rect: pygame.Rect,
  label: str,
  font: pygame.Font | None = None,
  label_color: tuple[int, int, int] = (220, 220, 220), # R G B
  color: tuple[int, int, int, int] = (30, 30, 30, 180), # R G B A
)
```

**Purpose:**

A general-purpose clickable button.

This button is _not_ a UIWidget because:

- It doesn’t live inside `SettingsMenu`
- It doesn’t expose a persistent `value`

Typical use cases:

- "Settings" button
- "Pause" button
- "Reset" button

### How to use

```python
button = Button(
  rect=(left=10, top=10, width=100, height=30),
  label="Settings",
)

button.handle_event(event)
if button.clicked:
    menu.open = not menu.open
    button.reset()
```

---

## Slider

```python
Slider(
  rect: pygame.Rect,
  min_val: float,
  max_val: float,
  start_val: float | None,
)
```

**Purpose:**

Allows the user to pick a numeric value by dragging a handle.

**Value:**

- `slider.value` → float

**Example:**

```python
speed_slider = Slider(
  rect=(left=140, top=50, width=160, height=14),
  min_val=1,
  max_val=20,
  start_val=5,
)
menu.add_widget("speed", speed_slider)

speed = menu.get("speed")
```

---

## ToggleButton

```python
ToggleButton(
  rect: pygame.Rect,
  label: str,
  value: bool = False
)
```

**Purpose:**

A simple on/off switch.

**Value:**

`True` or `False`

**Example:**

```python
trails_toggle = ToggleButton(
  rect=(left=140, top=80, width=160, height=22),
  label="Show Trails",
  value=True
)

menu.add_widget("trails", trails_toggle)

if menu.get("trails"):
    draw_trails()
```

---

## ColorSelector

```python
ColorSelector(
  rect: pygame.Rect,
  colors: list[tuple[int,int,int]],
  start_color: tuple[int, int, int]
)
```

**Purpose:**

Lets the user choose a color from a predefined list.

**Value:**

- `(R, G, B)` tuple

**Example:**

```python
color_selector = ColorSelector(
    rect=(left=140, top=120, width=160, height=20),
    colors=[(255,0,0), (0,255,0), (0,0,255)],
    start_color=colors[0],
)
menu.add_widget("color", color_selector)

color = menu.get("color")
```

---

## SettingsMenu

```python
menu = SettingsMenu(rect: pygame.Rect, font: pygame.Font)
```

**Purpose:**

A container panel that:

- Draws a background
- Manages widgets
- Routes events

### Responsibilities

- Keeps widgets organized
- Controls visibility (`menu.open`)
- Provides a clean API for reading values

### Adding widgets

```python
menu.add_widget("speed", speed_slider)
```

### Reading values

```python
speed = menu.get("speed")
```

### Event handling

```python
menu.handle_event(event)
```

### Drawing

```python
menu.draw(screen)
```

---

## Typical Game Loop Integration

```python
for event in pygame.event.get():
    settings_button.handle_event(event)
    menu.handle_event(event)

if settings_button.clicked:
    menu.open = not menu.open
    settings_button.reset()

menu.draw(screen)
```

---

## Design Philosophy

- Simple over clever
- No abstract base classes
- No inheritance chains deeper than 1 level
- Explicit is better than implicit

This system is meant to be:

- Easy to read
- Easy to debug
- Easy to extend

---

## Common Extensions (Future Ideas)

- Vertical layout helpers
- Labels as widgets
- Numeric value text on sliders
- Keyboard navigation
- Scrollable menus

---

## Final Notes

This UI system is intentionally lightweight. It’s meant as a foundation for:

- Learning architecture
- Building small tools
- Prototyping gameplay settings
