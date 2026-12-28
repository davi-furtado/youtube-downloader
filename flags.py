"""Flags drawn on a canvas: Windows has no flag emoji and no image files are needed."""

import math
import tkinter as tk

WIDTH, HEIGHT = 36, 24


def draw_brazil(canvas: tk.Canvas, x: float, y: float, w: float, h: float) -> None:
    canvas.create_rectangle(x, y, x + w, y + h, fill="#009739", width=0)
    cx, cy = x + w / 2, y + h / 2
    canvas.create_polygon(
        cx, y + h * 0.1, x + w * 0.92, cy, cx, y + h * 0.9, x + w * 0.08, cy,
        fill="#FEDD00",
    )
    radius = h * 0.24
    canvas.create_oval(cx - radius, cy - radius, cx + radius, cy + radius, fill="#012169", width=0)
    canvas.create_line(
        cx - radius * 0.95, cy - radius * 0.2,
        cx, cy - radius * 0.1,
        cx + radius * 0.95, cy + radius * 0.35,
        fill="#FFFFFF", width=max(1, h * 0.05), smooth=True,
    )


def draw_usa(canvas: tk.Canvas, x: float, y: float, w: float, h: float) -> None:
    stripe = h / 13
    for index in range(13):
        color = "#B22234" if index % 2 == 0 else "#FFFFFF"
        canvas.create_rectangle(
            x, y + index * stripe, x + w, y + (index + 1) * stripe, fill=color, width=0
        )
    canton_w, canton_h = w * 0.45, stripe * 7
    canvas.create_rectangle(x, y, x + canton_w, y + canton_h, fill="#3C3B6E", width=0)
    dot = max(0.5, h * 0.022)
    for row in range(4):
        for column in range(5):
            cx = x + canton_w * (column + 0.5) / 5
            cy = y + canton_h * (row + 0.5) / 4
            canvas.create_oval(cx - dot, cy - dot, cx + dot, cy + dot, fill="#FFFFFF", width=0)


def flag_button(master, draw, scale: float, background: str, command) -> tk.Canvas:
    """A clickable flag. `set_selected` on the result toggles its outline."""
    border = math.ceil(3 * scale)
    w, h = round(WIDTH * scale), round(HEIGHT * scale)
    canvas = tk.Canvas(
        master,
        width=w,
        height=h,
        highlightthickness=border,
        highlightbackground=background,
        highlightcolor=background,
        borderwidth=0,
        cursor="hand2",
        takefocus=True,
    )
    draw(canvas, border, border, w, h)
    canvas.bind("<Button-1>", lambda _event: command())
    canvas.bind("<Return>", lambda _event: command())
    canvas.bind("<space>", lambda _event: command())

    def set_selected(selected: bool) -> None:
        color = "#3B8ED0" if selected else background
        canvas.configure(highlightbackground=color, highlightcolor=color)

    canvas.set_selected = set_selected
    return canvas
