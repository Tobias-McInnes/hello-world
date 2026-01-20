"""GUI tool for drawing a perfect circle of any radius.

Run this module to open a small Tkinter application that lets you
choose a radius and draws the corresponding circle on a canvas.
"""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk


class CircleApp(tk.Tk):
    """Tkinter application that draws circles with user-provided radii."""

    CANVAS_SIZE = 500

    def __init__(self) -> None:
        super().__init__()
        self.title("Testing Circle Drawer")
        self.resizable(False, False)

        self._radius_var = tk.StringVar(value="100")

        self._build_widgets()
        self._draw_circle()

    def _build_widgets(self) -> None:
        """Construct the layout of the application."""
        main = ttk.Frame(self, padding=12)
        main.grid(row=0, column=0, sticky="nsew")

        label = ttk.Label(main, text="Radius (pixels):")
        label.grid(row=0, column=0, sticky="w")

        radius_entry = ttk.Entry(main, textvariable=self._radius_var, width=10)
        radius_entry.grid(row=0, column=1, padx=(6, 0))
        radius_entry.bind("<Return>", lambda event: self._draw_circle())

        draw_button = ttk.Button(main, text="Draw Circle", command=self._draw_circle)
        draw_button.grid(row=0, column=2, padx=(12, 0))

        self._canvas = tk.Canvas(
            main,
            width=self.CANVAS_SIZE,
            height=self.CANVAS_SIZE,
            background="white",
            highlightthickness=1,
            highlightbackground="#cccccc",
        )
        self._canvas.grid(row=1, column=0, columnspan=3, pady=(12, 0))

    def _draw_circle(self) -> None:
        """Draw a perfect circle using the radius specified by the user."""
        try:
            radius = float(self._radius_var.get())
        except ValueError:
            self.bell()
            return

        if radius <= 0:
            self.bell()
            return

        if radius * 2 > self.CANVAS_SIZE:
            radius = self.CANVAS_SIZE / 2
            self._radius_var.set(f"{radius:.0f}")

        center = self.CANVAS_SIZE / 2
        x0 = center - radius
        y0 = center - radius
        x1 = center + radius
        y1 = center + radius

        self._canvas.delete("all")
        self._canvas.create_oval(x0, y0, x1, y1, outline="#007bff", width=2)


if __name__ == "__main__":
    app = CircleApp()
    app.mainloop()
